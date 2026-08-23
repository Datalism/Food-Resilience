from __future__ import annotations

import json
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..models import Allocation, DecisionRecord, MatchProposal, Offer, SystemState
from ..schemas import DecisionCommit

ROLE_PERMISSIONS = {
    "accept_match": {"buyer", "hub_operator"},
    "reject_match": {"buyer", "hub_operator"},
    "set_mode": {"regional_coordinator", "emergency_authority"},
}


def get_mode(db: Session) -> str:
    row = db.get(SystemState, "policy_mode")
    return row.value if row else "normal"


def commit_decision(db: Session, cmd: DecisionCommit):
    if cmd.actor_role not in ROLE_PERMISSIONS[cmd.action]:
        raise PermissionError(f"Role {cmd.actor_role} cannot perform {cmd.action}")

    if cmd.action == "set_mode":
        if not cmd.requested_mode:
            raise ValueError("requested_mode is required")
        if cmd.requested_mode == "emergency" and cmd.actor_role != "emergency_authority":
            raise PermissionError("Only an emergency_authority can activate emergency mode")
        if cmd.requested_mode == "emergency" and not cmd.legal_basis:
            raise ValueError("Emergency mode requires an explicit legal_basis")
        state = db.get(SystemState, "policy_mode")
        previous = state.value if state else "normal"
        if state:
            state.value = cmd.requested_mode
        else:
            state = SystemState(key="policy_mode", value=cmd.requested_mode)
            db.add(state)
        decision = DecisionRecord(
            action=cmd.action,
            object_type="system",
            object_id="policy_mode",
            actor_id=cmd.actor_id,
            actor_role=cmd.actor_role,
            organisation_id=cmd.organisation_id,
            policy_mode=cmd.requested_mode,
            rationale=cmd.rationale,
            legal_basis=cmd.legal_basis,
            previous_state=previous,
            new_state=cmd.requested_mode,
        )
        db.add(decision)
        db.commit()
        db.refresh(decision)
        return decision

    proposal = db.get(MatchProposal, cmd.object_id)
    if not proposal:
        raise LookupError("Match proposal not found")
    if cmd.organisation_id is None or cmd.organisation_id != proposal.need.organisation_id:
        raise PermissionError("Match decisions must be made by the organisation that published the need")
    if proposal.status != "proposed":
        raise ValueError(f"Proposal is already {proposal.status}")

    previous = proposal.status
    if cmd.action == "reject_match":
        proposal.status = "rejected"
        decision = DecisionRecord(
            action=cmd.action,
            object_type="match_proposal",
            object_id=proposal.id,
            actor_id=cmd.actor_id,
            actor_role=cmd.actor_role,
            organisation_id=cmd.organisation_id,
            policy_mode=get_mode(db),
            rationale=cmd.rationale,
            legal_basis=cmd.legal_basis,
            previous_state=previous,
            new_state="rejected",
        )
        db.add(decision)
        db.commit()
        db.refresh(decision)
        return decision

    # accept_match: the decision changes state and commits quantities.
    proposal.status = "accepted"
    allocation = Allocation(proposal_id=proposal.id, need_id=proposal.need_id)
    db.add(allocation)
    db.flush()
    for item in proposal.items:
        offer = db.get(Offer, item.offer_id)
        if not offer or offer.status != "open" or offer.quantity < item.quantity:
            db.rollback()
            raise ValueError("One or more offers changed; regenerate the proposal before deciding")
        offer.quantity -= item.quantity
        if offer.quantity <= 0:
            offer.status = "allocated"

    if proposal.total_quantity >= proposal.need.quantity:
        proposal.need.status = "allocated"
    else:
        proposal.need.status = "partially_allocated"

    decision = DecisionRecord(
        action=cmd.action,
        object_type="match_proposal",
        object_id=proposal.id,
        actor_id=cmd.actor_id,
        actor_role=cmd.actor_role,
        organisation_id=cmd.organisation_id,
        policy_mode=get_mode(db),
        rationale=cmd.rationale,
        legal_basis=cmd.legal_basis,
        previous_state=previous,
        new_state=json.dumps({"proposal": "accepted", "allocation_id": allocation.id}),
    )
    db.add(decision)
    db.flush()
    allocation.committed_by_decision_id = decision.id
    db.commit()
    db.refresh(decision)
    return decision
