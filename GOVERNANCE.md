# Project Governance

## Food Resilience Node

**Project steward:** Digital Crossroads  
**Repository:** Datalism / food-resilience-node

## 1. Purpose

Food Resilience Node is an open reference implementation for federated food-system resilience.

The project exists to explore and demonstrate how autonomous food-system actors can coordinate dynamically without requiring:

- common ownership;
- a single central platform;
- centralised control of participant data; or
- transfer of legitimate decision authority to software.

The project combines software development, systems architecture and applied research.

---

## 2. Project stewardship

Digital Crossroads is the originating organisation and project steward.

Digital Crossroads maintains responsibility for the official Food Resilience Node reference implementation, including:

- official releases;
- reference architecture;
- project governance;
- core design principles;
- security policy;
- compatibility requirements;
- official documentation;
- use of the Digital Crossroads name in connection with official releases.

The project may evolve toward broader governance as the contributor and deployment community develops.

No such transition is implied by the current governance model.

---

## 3. Open participation

The project welcomes:

- research use;
- deployments;
- forks;
- experiments;
- issue reports;
- documentation improvements;
- standards mappings;
- adapters;
- software contributions;
- empirical research;
- proposals for new functionality.

Participation in the project does not automatically confer authority over official releases or project governance.

---

## 4. Maintainers

Maintainers are individuals authorised by Digital Crossroads to review and merge changes into the official repository.

Maintainers may:

- review pull requests;
- manage issues;
- approve documentation;
- maintain tests;
- prepare releases;
- manage project milestones.

Changes to designated governance-critical files may require approval from a project steward or CODEOWNER.

These files include, at minimum:

- `GOVERNANCE.md`;
- `DECISION-RIGHTS.md`;
- `LICENSE`;
- `NOTICE`;
- `CITATION.cff`;
- `SECURITY.md`;
- standards and compatibility specifications.

---

## 5. Decision-making

The project should favour transparent technical discussion and documented decisions.

Routine implementation decisions may be made through normal issue and pull-request review.

Significant architectural or governance changes should normally:

1. be described in an issue or design proposal;
2. identify the problem being addressed;
3. explain relevant alternatives;
4. identify effects on interoperability and decision rights;
5. receive maintainer review;
6. be recorded in the repository.

Digital Crossroads retains final authority over the official reference implementation while it remains project steward.

---

## 6. Architectural principles

Official releases should seek to preserve the following principles.

### Federation over forced centralisation

Participants should be able to operate independent systems and exchange selected information through defined interfaces.

### Interoperability over platform lock-in

The architecture should favour open standards and documented interfaces wherever practical.

### Data sovereignty

Participants should retain meaningful control over data they originate.

### Data minimisation

Coordination should not require unnecessary disclosure of operational data.

### Explicit decision authority

Algorithms may inform or recommend decisions but should not silently acquire commercial or public authority.

See `DECISION-RIGHTS.md`.

### Graceful degradation

Critical functionality should not assume continuous access to a single cloud platform or central service.

### Inspectability

Important matching, allocation and governance logic should be understandable and auditable.

---

## 7. Research lineage

Food Resilience Node is developed in association with the Digital Crossroads food-resilience research programme.

The architecture is informed by the dynamic strategic network approach described by Mulligan, Kumar & Berti (2025).

The Digital Crossroads work extends this research into a concrete reference architecture addressing:

- food-system coordination;
- Swedish and European resilience;
- public procurement;
- distributed storage and logistics;
- data sovereignty;
- explicit decision retention;
- interoperability.

Users should consult `CITATION.cff` for citation information.

---

## 8. Standards

The project should prefer recognised standards where doing so improves interoperability.

Current and planned areas include:

- Data Food Consortium models for food-system exchange;
- GS1 EPCIS for supply-chain events and traceability;
- OpenID Connect for identity;
- PostGIS for spatial information.

Future work includes evaluation of:

- Eclipse Dataspace Components (EDC);
- ETSI NGSI-LD.

The inclusion of a standards adapter in the research prototype must not be interpreted as formal certification or conformance unless explicitly stated.

---

## 9. Compatibility and extensions

Third parties are encouraged to:

- build adapters;
- create regional deployments;
- connect existing food-system software;
- create alternative user interfaces;
- develop additional matching methods.

Official compatibility claims may in future be governed by a published interoperability specification and test suite.

---

## 10. Forks

The Apache-2.0 licence permits forks and derivative implementations.

Forks may describe themselves as based on or derived from Food Resilience Node.

The software licence does not grant permission to imply endorsement by Digital Crossroads.

See any applicable trademark policy for use of project and organisational names.

---

## 11. Changes to governance

This document may evolve as the project grows.

Significant changes should be documented through repository history and release notes.

The current project steward may establish more representative technical or community governance where justified by project scale and participation.
