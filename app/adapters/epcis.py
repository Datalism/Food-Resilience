"""Minimal EPCIS-like audit export.

The prototype does not claim GS1 EPCIS conformance. This adapter demonstrates the
separation between commercial coordination data and visibility/audit events.
"""
from datetime import timezone


def decision_to_epcis_like(decision):
    ts = decision.created_at
    if ts.tzinfo is None:
        ts = ts.replace(tzinfo=timezone.utc)
    return {
        "type": "ObjectEvent",
        "eventTime": ts.isoformat(),
        "action": "OBSERVE",
        "bizStep": "urn:frn:bizstep:decision",
        "disposition": f"urn:frn:decision:{decision.action}",
        "readPoint": {"id": decision.organisation_id or "urn:frn:system"},
        "ilmd": {
            "actorId": decision.actor_id,
            "actorRole": decision.actor_role,
            "policyMode": decision.policy_mode,
            "objectType": decision.object_type,
            "objectId": decision.object_id,
            "rationale": decision.rationale,
        },
        "note": "Illustrative EPCIS 2.0 mapping; not a certified EPCIS repository/export.",
    }
