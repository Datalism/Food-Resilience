# Software architecture note - Food Resilience Node v0.1

## Purpose

Food Resilience Node v0.1 is a small, executable reference implementation accompanying the Digital Crossroads 2026 food-resilience report. Its purpose is to test a narrow proposition: can autonomous food-system actors expose limited information about what they have, need or can do, and allow software to assemble feasible temporary supply networks without centralising ownership or decision authority?

This proposition directly operationalises the **dynamic strategic network** concept discussed by Mulligan, Kumar & Berti (2025). The prototype extends that research by making decision rights explicit in software: recommendations are generated computationally, but operative decisions are made by named actors acting under defined organisational or public authority.

## Components built

### FastAPI application
Provides REST/OpenAPI interfaces for organisations, locations, products, offers, needs, capacity, disruptions, matching, decisions, federation export and audit export.

### SQLAlchemy data layer
Keeps the prototype portable. SQLite is the default so the demonstration can run on a laptop with minimal setup. A production-oriented deployment should move to PostgreSQL/PostGIS for spatial indexing, geofencing and regional queries.

### Matching service
Constructs a bundle of available offers for a specified need. It considers product compatibility, time windows, price constraints, distance and active disruption penalties. Policy mode changes *ranking weights* only. It never changes ownership or commits an allocation.

### Decision service
Creates the critical control boundary. Match acceptance/rejection additionally require the deciding organisation to be the organisation that published the need; policy-mode changes require the relevant public role and written rationale. Emergency-mode activation additionally requires an emergency-authority role and a legal-basis field. Accepted decisions create allocations and decrement offered inventory atomically.

### Decision audit
Every operative decision is written as a distinct record with actor, role, organisation, policy mode, rationale, legal basis and before/after state. The intended production design is append-only and tamper-evident.

### Synthetic Sweden demonstration
The seed script creates producers in Södermanland, Östergötland and Västmanland, Stockholm municipal/hospital demand, a food hub, cold storage and logistics capacity. It supports simple normal-market and disruption demonstrations without exposing real farmer data.

### Browser dashboard
A deliberately minimal user interface shows policy mode, offers, needs and disruptions and can request a supplier proposal. It visibly states that the proposal is non-binding.

### DFC adapter sketch
The node exposes an illustrative linked-data-style representation of offers and needs informed by the Data Food Consortium standard. DFC v2.0 is an especially relevant foundation because it is designed to standardise requests, offers, orders and logistics information across diverse short-food-supply-chain platforms rather than create one dominant platform. Production implementation should validate exact classes/properties against the current DFC v2 ontology and interoperability tests.

### EPCIS adapter sketch
The decision audit can be rendered as EPCIS-like visibility events. GS1 EPCIS 2.0 is intended for sharing visibility event data across organisations and supports JSON/JSON-LD and REST. v0.1 uses it only as an architectural illustration; it is not a certified EPCIS repository.

## Software deliberately deferred

### Eclipse Dataspace Components (EDC) - future work
EDC should be introduced when the prototype moves from a trusted demonstration network to cross-institutional federation. Its value is policy-controlled discovery and exchange: catalogues, participant trust, data-transfer agreements and data sovereignty across organisations that may not share a single operator. Adding EDC too early would obscure the more basic research question of whether the coordination model works.

### ETSI NGSI-LD - future work
NGSI-LD should be introduced when the network needs continuously updated context/digital-twin information - for example warehouse capacity, drought status, route availability, cold-chain condition or regional inventories - and subscriptions across many sources. It is well suited to a later cross-sector resilience layer, but not necessary to prove v0.1's offer/need/capacity/decision model.

### Keycloak - integration target
Production identity should use OIDC/OAuth-based claims rather than demo identifiers supplied in request bodies. Keycloak is an appropriate open-source identity provider because it supports OIDC, OAuth 2.0 and SAML. The v0.1 decision model has been structured so actor identity/role claims can later be sourced from an identity provider.

### PostGIS - deployment target
Food resilience is geographic. PostgreSQL/PostGIS should replace the portable distance function when the project begins regional pilots, enabling spatial indexes and robust geographic queries.

### NATS/JetStream - federation event layer
A later multi-node implementation will need reliable event distribution for inventory changes, disruptions and offer/need updates. NATS/JetStream is a plausible lightweight option, but it is unnecessary for a single-node research prototype.

## Decision-retention principle

The architecture is intentionally asymmetric:

1. **Software may know more quickly.** It can combine data and identify feasible options.
2. **Software may recommend more consistently.** It can expose trade-offs and shortfalls.
3. **Software does not acquire authority merely because it can optimise.** Commercial commitments remain with owners/buyers; public emergency powers remain with legally authorised institutions.

In normal mode this preserves market and organisational autonomy. In emergency mode it prevents an optimisation system from silently becoming an allocation authority. The system applies emergency weights/rules only *after* an authorised human has activated the relevant mode, with the legal basis recorded.

## Relationship to the Digital Crossroads report

The report proposes a federated Swedish-European architecture in which autonomous producers connect to local and regional resilience nodes, which can then federate across Sweden, the Nordic region and Europe. This software implements the lowest viable digital layer of that proposal: local publication of offers/needs/capacity, algorithmic discovery, explicit human decision, and a federation export boundary.

It therefore should be understood as **executable design research**, not finished national infrastructure.

## Relationship to Mulligan et al.

Mulligan et al. argue that digital technologies can support resilience by enabling dynamically reconfigurable networks rather than simply optimising centralised infrastructure. Food Resilience Node v0.1 translates that idea into four software invariants:

- nodes/participants remain organisationally autonomous;
- only limited coordination data need be published;
- temporary networks are assembled around a specific need or disruption;
- coordination does not imply transfer of decision authority.

The last point is an explicit Digital Crossroads extension: federation must preserve not only technical autonomy but **decision sovereignty**.

## References and standards used

- Digital Crossroads (2026). *Resilient Food Systems in an Age of Compound Shocks: Climate, conflict and the case for digitally federated food infrastructure in Sweden and Europe.*
- Mulligan, C., Kumar, S. G., & Berti, G. (2025). *Community-Based Resilience: Digital Technologies for Living within Planetary Boundaries.* Technological Forecasting & Social Change. Preprint arXiv:2411.00682.
- Data Food Consortium. DFC Standard v2.0 (2026), https://dfc-standard.org/
- GS1. EPCIS Standard 2.0.1, https://ref.gs1.org/standards/epcis/2.0.1/
- Eclipse Foundation. Eclipse Dataspace Components, https://projects.eclipse.org/projects/technology.edc
- ETSI. NGSI-LD Context Information Management API, https://cim.etsi.org/NGSI-LD/official/
- farmOS API documentation, https://farmos.org/development/api/
- Open Food Network software roadmap 2026, https://community.openfoodnetwork.org/t/software-roadmap-2026/3962
