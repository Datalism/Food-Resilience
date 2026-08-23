# Decision Rights

## Food Resilience Node

**Project steward:** Digital Crossroads  
**Status:** Research prototype / reference implementation

## 1. Core principle

Food Resilience Node is designed around a simple principle:

> **Algorithms recommend. People and organisations decide.**

The ability of software to calculate, rank, predict, match or optimise does not give the software authority to make an operative decision.

Decision authority remains with the person, organisation or public institution that already possesses the relevant commercial, contractual, organisational or legal authority.

The system is intended to improve coordination without silently transferring decision rights to a platform operator, algorithm or central database.

---

## 2. Three distinct layers

Food Resilience Node separates:

### Information

The system may collect, receive, validate and display authorised information concerning:

- offers;
- needs;
- available capacity;
- locations;
- products;
- inventories;
- logistics;
- disruptions;
- risks;
- relevant contextual information.

Publication of information does not itself transfer ownership or decision authority.

### Coordination

The system may:

- identify possible matches;
- aggregate multiple suppliers;
- identify alternative routes;
- discover storage, processing or transport capacity;
- rank options;
- calculate constraints;
- identify shortages;
- identify resilience risks;
- generate recommendations.

A recommendation remains a recommendation until an authorised actor accepts or otherwise acts upon it.

### Decision

Operative decisions remain with authorised human or organisational actors.

These include decisions that:

- commit resources;
- create contractual obligations;
- transfer ownership;
- accept procurement;
- reserve capacity;
- activate emergency powers;
- prioritise populations;
- impose compulsory allocations.

---

## 3. Decision-right matrix

| Action | Decision authority | Permitted software role |
|---|---|---|
| Publish an offer | Producer, cooperative or authorised asset owner | Validate and publish authorised information |
| Change or withdraw an offer | Offer owner | Process authorised changes |
| Publish a procurement need | Buyer or authorised procuring body | Validate and publish the need |
| Recommend suppliers | None required for recommendation | Calculate and rank possible matches |
| Aggregate several producers into a proposed supply bundle | None required for recommendation | Generate proposed bundle |
| Accept a commercial match | Organisation that owns the need, or an authorised representative | Record and implement authorised acceptance |
| Commit food inventory | Inventory owner or authorised representative | Record authorised commitment |
| Commit storage capacity | Capacity owner | Propose capacity and record authorised commitment |
| Commit processing capacity | Processor / capacity owner | Propose capacity and record authorised commitment |
| Commit transport capacity | Transport provider / capacity owner | Propose capacity and record authorised commitment |
| Set or negotiate commercial price | Relevant commercial actors | Display, calculate or support negotiation |
| Change regional alert status | Public or regional actor acting within its mandate | Apply authorised status change |
| Declare an emergency | Legally competent public authority | No authority to declare |
| Activate emergency software mode | Properly authorised emergency actor | Activate only following an authorised instruction |
| Establish emergency priorities | Legally competent authority under applicable law | Display and apply authorised priorities |
| Recommend emergency allocations | No decision authority required for recommendation | Generate options for authorised decision-makers |
| Exercise compulsory allocation powers | Legally competent public authority | Not performed autonomously by the software |
| Change project governance rules | Digital Crossroads / authorised project governance | Record and publish approved changes |

---

## 4. Offers and commitments

In the v0.1 reference implementation, a published offer is treated as a firm offer authorised by the organisation that publishes it.

Future versions may distinguish between:

- indicative availability;
- firm offers;
- reserved inventory;
- contracted inventory.

Where an offer is indicative, an explicit second confirmation by the seller or capacity owner should be required before commitment.

---

## 5. Buyer authority

The ability to view a procurement need does not give another participant authority to accept a transaction on behalf of the buyer.

A normal commercial match may only be accepted by:

- the organisation that owns the need; or
- a user explicitly authorised to act for that organisation.

A regional coordinator does not automatically inherit purchasing authority over participating organisations.

---

## 6. Capacity-owner authority

Storage, transport, processing and other capacity remain under the control of their owners or authorised operators.

The software may discover and recommend available capacity.

It may not commit that capacity without the appropriate authority.

---

## 7. Emergency authority

Emergency functionality must not create new public powers.

Where an emergency mode exists:

1. an appropriately authorised actor must activate it;
2. the authority or legal basis should be recorded;
3. applicable rules and priorities should be identifiable;
4. material decisions should remain auditable;
5. the software should distinguish recommendations from legally binding instructions.

Food Resilience Node v0.1 does not implement compulsory emergency allocation.

Any future implementation of public emergency powers must be designed around the applicable law and institutional mandate.

---

## 8. Auditability

Material operative decisions should record, where practicable:

- who made the decision;
- the organisation represented;
- the role or authority relied upon;
- when the decision was made;
- what was approved;
- what recommendation or information was presented;
- which system mode or policy applied;
- the stated reason or legal basis where appropriate.

The objective is not surveillance of participants.

The objective is accountability for decisions that affect shared food-system resources.

---

## 9. Data does not imply authority

Access to data does not confer authority over the organisation or asset described by that data.

For example:

- seeing farm inventory does not give the platform control over that inventory;
- seeing spare warehouse capacity does not permit the platform to reserve it;
- observing a shortage does not permit an algorithm to requisition food;
- calculating an optimal allocation does not make that allocation legitimate.

---

## 10. Data minimisation

Food Resilience Node should normally exchange only the information required for coordination.

Participants should not be required to expose their entire operational databases.

The preferred model is:

> **Publish necessary availability and constraints, not everything the participant knows.**

---

## 11. Future automated systems

Future AI, optimisation or digital-twin components must preserve the same separation between:

- recommendation;
- authority;
- commitment.

Increasing computational capability must not silently expand software decision rights.

---

## 12. Project invariant

The following principle is intended to remain an architectural invariant of Food Resilience Node:

> **Coordination may become increasingly automated. Legitimate decision authority must remain explicit.**
