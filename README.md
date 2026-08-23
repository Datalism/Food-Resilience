# Food Resilience Node v0.1

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22072251.svg)](https://doi.org/10.5281/zenodo.22072251)

**Status: research prototype / reference implementation. Not for operational food-security decision-making.**

This repository demonstrates a minimum digital coordination layer for federated food systems. It is designed to accompany the Digital Crossroads report *Resilient Food Systems in an Age of Compound Shocks* (2026) and to make one part of the architecture proposed there executable.

The design is also explicitly related to Mulligan, Kumar & Berti's research on community-based resilience https://doi.org/10.1016/j.techsoc.2025.102915 and **dynamic strategic networks**: autonomous actors publish limited information about offers, needs and capabilities; software discovers feasible temporary networks; decision authority remains with the relevant people and institutions.

## The key rule

> **Algorithms recommend. People and organisations decide.**

The matching engine may propose that several producers collectively satisfy a buyer's need. It cannot commit stock, transfer ownership, activate emergency priority rules, or exercise public authority. In v0.1, an offer is treated as a firm offer already authorised by its owner when published; indicative offers with a separate seller-confirmation step are future work. A separate decision endpoint requires an identified actor, authorised role, rationale, and - for emergency activation - an explicit legal basis. Decisions are stored in an append-only audit table.

## What v0.1 includes

- Organisations, locations and products
- Offers, needs and shared capacities
- A geographic supplier-bundling matcher
- Disruption penalties for drought/heat/fertilizer/logistics events
- Normal / heightened / emergency policy modes
- Human decision commitment and audit trail
- Synthetic Swedish demo data
- Simple browser dashboard and OpenAPI interface
- Illustrative DFC-style federation export
- Illustrative GS1 EPCIS-style decision/event export

The DFC and EPCIS adapters are **mapping sketches**, not claims of standards conformance.

## Quick start (local Python)

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python -m app.seed
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/` for the demo and `http://127.0.0.1:8000/docs` for the API explorer.

## Run tests

```bash
pytest -q
```

## Decision rights

See `docs/decision-rights.md`. In brief:

| Decision | Retained by | What software may do |
|---|---|---|
| Publish an offer and its terms | Producer / asset owner | Validate and expose permitted fields |
| Purchase / accept a proposed bundle | Buyer or authorised procurement actor | Rank and propose bundles |
| Commit storage/processing/transport capacity | Capacity owner | Discover available capacity |
| Change regional alert mode | Regional coordinator within mandate | Display and apply approved mode |
| Activate emergency priority rules | Legally empowered emergency authority | Enforce rules *after* explicit activation |
| Allocate scarce food under emergency powers | Public authority under applicable law | Recommend options and record decision |

## Future work deliberately not implemented in v0.1

- **Eclipse Dataspace Components (EDC):** for cross-institution policy-controlled data-space federation, contracts, catalogues and stronger data sovereignty.
- **ETSI NGSI-LD:** for shared context/digital-twin information and subscriptions across farms, hubs, logistics, climate and infrastructure.
- Keycloak/OIDC integration for production identity and role claims.
- PostGIS-backed spatial queries (the data model is already geographic; v0.1 uses portable Python distance calculations so it runs with SQLite).
- NATS/JetStream event distribution between nodes.
- Certified DFC v2 and EPCIS 2.0 adapters.
- Multi-node signed federation and policy negotiation.

## Research references
### Software DOI

Food Resilience Node v0.1.1  
Digital Crossroads, 2026  
DOI: https://doi.org/10.5281/zenodo.22072251

- Digital Crossroads (2026), *Resilient Food Systems in an Age of Compound Shocks: Climate, conflict and the case for digitally federated food infrastructure in Sweden and Europe*.
- Mulligan, C., Kumar, S. G., & Berti, G. (2025), *Community-Based Resilience: Digital Technologies for Living within Planetary Boundaries*, Technological Forecasting & Social Change. Preprint: arXiv:2411.00682.

See `docs/software-note.md` for the fuller architecture and standards rationale.
