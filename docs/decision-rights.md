# Decision rights and accountability

The reference implementation separates **information**, **coordination**, and **decision** layers.

## 1. Information layer
Software can store, validate, filter and share information that actors choose to publish: offers, needs, capacities, locations, disruption notices and status.

**Authority remains with the data holder** over whether an offer/capacity is published and at what visibility level.

## 2. Coordination layer
Software can rank candidates, calculate distance, identify shortfalls, apply approved risk weights, and produce temporary network proposals.

**A proposal has no operative effect.** It cannot decrement inventory or create an allocation.

## 3. Decision layer
An operative state change requires a decision record containing:

- identified actor
- actor role
- organisation (when relevant)
- action
- object affected
- policy mode
- rationale
- legal basis when public emergency powers are exercised
- before/after state
- timestamp

### Authority matrix

| Action | Authorised role(s) in v0.1 | Safeguard |
|---|---|---|
| Accept/reject a match | buyer or hub operator for the organisation that published the need | explicit `/decisions/commit` call plus organisation ownership check |
| Set normal/heightened mode | regional coordinator or emergency authority | decision audit |
| Set emergency mode | emergency authority only | legal basis required |
| Change producer offer | producer-side workflow (future auth integration) | data-holder authority |
| Commit third-party capacity | capacity owner (future workflow) | separate consent/commitment required |

The v0.1 API only operationalises match acceptance and policy-mode activation. It intentionally leaves seller confirmation, logistics contracting, procurement law checks and emergency allocation workflows incomplete rather than silently automating them.

## Why this matters

This boundary is a direct response to the governance problem in federated critical infrastructure: greater visibility and coordination should **not** imply centralised control. The system can reduce transaction costs without transferring sovereign, commercial or professional judgement to an optimisation engine.
