# Security Policy

## Food Resilience Node

Food Resilience Node is currently a **research prototype**.

It has not been certified or validated for safety-critical, emergency, procurement or production food-system operation.

## Supported versions

During the research-prototype phase, only the latest tagged release is expected to receive security fixes.

| Version | Supported |
|---|---|
| latest tagged release | Yes |
| older prototypes | No guarantee |

---

## Reporting a vulnerability

Please do **not** publish exploitable security vulnerabilities as public GitHub Issues.

Until a dedicated project security address is published, use GitHub's private vulnerability reporting functionality if enabled for this repository.

Repository administrators should enable:

**Settings → Security → Private vulnerability reporting**

Once Digital Crossroads establishes a dedicated security email address, it should be added here.

---

## Please include

Where possible, a vulnerability report should contain:

- affected version;
- affected component;
- description of the vulnerability;
- reproduction steps;
- likely impact;
- potential mitigation;
- whether the vulnerability is already publicly known.

Do not include real participant data or unrelated sensitive information.

---

## Secrets

Never commit:

- passwords;
- API keys;
- access tokens;
- private certificates;
- signing keys;
- production database credentials;
- private `.env` files.

Use `.env.example` for safe configuration examples.

Actual `.env` files must remain outside version control.

---

## Prototype limitations

The current implementation should not be treated as production security architecture.

Before operational deployment, the project will require additional work including:

- production identity and access management;
- proper organisation-scoped authorisation;
- authentication through OIDC or equivalent;
- secrets management;
- encrypted transport;
- database hardening;
- rate limiting;
- input validation;
- dependency scanning;
- container scanning;
- signed releases;
- backup and recovery procedures;
- audit-log integrity;
- incident-response procedures;
- threat modelling;
- penetration testing;
- privacy and GDPR assessment where applicable.

---

## Decision integrity

Security includes protection of decision authority.

The system must prevent unauthorised actors from:

- accepting another organisation's procurement;
- committing another organisation's inventory;
- reserving another participant's capacity;
- changing emergency modes without authority;
- modifying decision records;
- impersonating authorised organisations.

Changes affecting these controls should receive explicit security and decision-right review.

See `DECISION-RIGHTS.md`.

---

## Data minimisation

The system should collect and expose only the information required for legitimate coordination.

A security compromise becomes more consequential when unnecessary commercial or personal information has been centralised.

Federated and minimal-data approaches are therefore part of the project's security model.

---

## Emergency and resilience considerations

A future operational food-resilience system must assume that digital infrastructure itself may become degraded during a crisis.

Future designs should consider:

- intermittent connectivity;
- unavailable regional nodes;
- cyberattack;
- compromised credentials;
- loss of cloud services;
- failed identity providers;
- offline verification;
- manual fallback procedures.

No critical food-system function should depend on an untested assumption of permanent network availability.
