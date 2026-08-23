"""Illustrative DFC mapping.

This is deliberately labelled an adapter sketch, not a claim of DFC v2 certification.
It demonstrates how the node can expose offers/needs using linked-data-friendly fields
while preserving the node's internal decision model.
"""

DFC_CONTEXT = "https://dfc-standard.org/"


def offer_to_dfc_like(offer):
    return {
        "@context": DFC_CONTEXT,
        "@id": f"urn:frn:offer:{offer.id}",
        "@type": "Offer",
        "offeredBy": f"urn:frn:organisation:{offer.organisation_id}",
        "product": f"urn:frn:product:{offer.product_id}",
        "quantity": {"value": offer.quantity, "unit": offer.unit},
        "availableFrom": offer.available_from.isoformat(),
        "availableTo": offer.available_to.isoformat(),
        "visibility": offer.visibility,
        "note": "Illustrative mapping; validate against the current DFC v2 ontology before production use.",
    }


def need_to_dfc_like(need):
    return {
        "@context": DFC_CONTEXT,
        "@id": f"urn:frn:need:{need.id}",
        "@type": "Request",
        "requestedBy": f"urn:frn:organisation:{need.organisation_id}",
        "product": f"urn:frn:product:{need.product_id}",
        "quantity": {"value": need.quantity, "unit": need.unit},
        "requiredFrom": need.required_from.isoformat(),
        "requiredTo": need.required_to.isoformat(),
        "note": "Illustrative mapping; validate against the current DFC v2 ontology before production use.",
    }
