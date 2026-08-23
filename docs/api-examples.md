# API examples

After seeding and starting the server:

```bash
curl http://127.0.0.1:8000/needs
```

Copy a need id and request a recommendation:

```bash
curl -X POST http://127.0.0.1:8000/matches/propose \
  -H 'content-type: application/json' \
  -d '{"need_id":"<NEED_ID>","policy_mode":"normal"}'
```

The response explicitly says that no allocation has occurred.

To accept after human review:

```bash
curl -X POST http://127.0.0.1:8000/decisions/commit \
  -H 'content-type: application/json' \
  -d '{
    "action":"accept_match",
    "object_id":"<PROPOSAL_ID>",
    "actor_id":"procurement-officer-01",
    "actor_role":"buyer",
    "rationale":"Reviewed quantity, price and delivery feasibility. Approved for municipal kitchens."
  }'
```

Emergency mode cannot be activated by the algorithm or a normal coordinator:

```bash
curl -X POST http://127.0.0.1:8000/decisions/commit \
  -H 'content-type: application/json' \
  -d '{
    "action":"set_mode",
    "object_id":"policy_mode",
    "actor_id":"regional-duty-officer",
    "actor_role":"emergency_authority",
    "rationale":"Emergency allocation rules activated following formal declaration.",
    "legal_basis":"Example emergency food supply order",
    "requested_mode":"emergency"
  }'
```
