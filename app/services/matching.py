from __future__ import annotations

import json
from math import asin, cos, radians, sin, sqrt
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..models import Disruption, MatchProposal, MatchProposalItem, Need, Offer


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    r = 6371.0088
    dlat = radians(lat2 - lat1)
    dlon = radians(lon2 - lon1)
    a = sin(dlat / 2) ** 2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon / 2) ** 2
    return 2 * r * asin(sqrt(a))


def _disruption_penalty(db: Session, offer: Offer) -> float:
    disruptions = db.scalars(select(Disruption).where(Disruption.active.is_(True))).all()
    penalty = 0.0
    for d in disruptions:
        if d.region == offer.location.region and (d.product_id is None or d.product_id == offer.product_id):
            penalty += d.severity * 10.0
    return penalty


def propose_match(db: Session, need: Need, policy_mode: str = "normal") -> MatchProposal:
    offers = db.scalars(
        select(Offer).where(
            Offer.product_id == need.product_id,
            Offer.status == "open",
            Offer.quantity > 0,
        )
    ).all()

    candidates = []
    for offer in offers:
        if offer.available_to < need.required_from or offer.available_from > need.required_to:
            continue
        if need.max_unit_price is not None and offer.unit_price is not None and offer.unit_price > need.max_unit_price:
            continue
        distance = haversine_km(
            need.location.latitude,
            need.location.longitude,
            offer.location.latitude,
            offer.location.longitude,
        )
        if need.max_distance_km is not None and distance > need.max_distance_km:
            continue
        penalty = _disruption_penalty(db, offer)
        price = offer.unit_price if offer.unit_price is not None else 0.0
        if policy_mode == "emergency":
            # In emergency mode, availability and reliability dominate price.
            rank_score = distance * 0.15 + price * 0.05 + penalty
        elif policy_mode == "heightened":
            rank_score = distance * 0.35 + price * 0.2 + penalty
        else:
            rank_score = distance * 0.5 + price * 0.5 + penalty
        candidates.append((rank_score, distance, offer))

    candidates.sort(key=lambda x: x[0])
    remaining = need.quantity
    proposal = MatchProposal(
        need_id=need.id,
        policy_mode=policy_mode,
        status="proposed",
        total_quantity=0,
        score=0,
    )
    reasons = []
    total_rank = 0.0
    for rank_score, distance, offer in candidates:
        if remaining <= 0:
            break
        q = min(remaining, offer.quantity)
        proposal.items.append(
            MatchProposalItem(
                offer_id=offer.id,
                quantity=q,
                distance_km=round(distance, 2),
                unit_price=offer.unit_price,
            )
        )
        total_rank += rank_score * q
        reasons.append(
            {
                "offer_id": offer.id,
                "organisation": offer.organisation.name,
                "region": offer.location.region,
                "quantity": q,
                "distance_km": round(distance, 2),
                "disruption_penalty": _disruption_penalty(db, offer),
            }
        )
        remaining -= q

    proposal.total_quantity = need.quantity - remaining
    proposal.score = round(total_rank / proposal.total_quantity, 3) if proposal.total_quantity else 999999
    proposal.reasoning_json = json.dumps(
        {
            "decision_boundary": "recommendation_only",
            "message": "The algorithm proposes a feasible bundle. It does not commit supply or capacity.",
            "requested_quantity": need.quantity,
            "matched_quantity": proposal.total_quantity,
            "shortfall": max(0.0, remaining),
            "policy_mode": policy_mode,
            "items": reasons,
        }
    )
    db.add(proposal)
    db.commit()
    db.refresh(proposal)
    return proposal
