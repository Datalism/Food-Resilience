# Contributing to Food Resilience Node

Thank you for your interest in contributing.

Food Resilience Node is an open reference implementation and research project exploring federated food-system resilience.

Contributions may include:

- software;
- tests;
- documentation;
- bug reports;
- standards mappings;
- scenario models;
- synthetic datasets;
- research;
- usability improvements;
- interoperability adapters.

## Before contributing

Please read:

- `README.md`
- `GOVERNANCE.md`
- `DECISION-RIGHTS.md`
- `SECURITY.md`

The project's central architectural constraint is:

> **Algorithms recommend. People and organisations decide.**

Contributions should not silently transfer decision authority to optimisation or platform software.

## Reporting bugs and proposing features

Please use GitHub Issues.

A useful issue should describe:

- the problem;
- expected behaviour;
- observed behaviour;
- steps to reproduce where applicable;
- relevant environment information;
- why the change matters.

For major architectural proposals, please describe the proposal before implementing a large pull request.

## Development setup

Clone the repository:

```bash
git clone https://github.com/Datalism/food-resilience-node.git
cd food-resilience-node
```

Create an environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows:

```powershell
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create local configuration:

```bash
cp .env.example .env
```

Run tests:

```bash
pytest -q
```

Run the application:

```bash
python -m app.seed
uvicorn app.main:app --reload
```

## Branches

Please create a branch for substantive changes.

Examples:

```text
feature/capacity-confirmation
fix/matching-quantity
docs/decision-rights
standards/dfc-adapter
```

Avoid mixing unrelated changes in one pull request.

## Pull requests

A pull request should explain:

1. what changed;
2. why it changed;
3. how it was tested;
4. whether it affects the data model;
5. whether it affects decision rights;
6. whether it affects interoperability;
7. whether it introduces new dependencies.

Where relevant, include tests.

## Decision-right review

Any contribution affecting:

- matching;
- allocation;
- procurement;
- emergency modes;
- pricing;
- commitments;
- resource prioritisation;
- identity or permissions;

should explicitly answer:

> **Who has authority before this change, and who has authority afterwards?**

If the answer changes, the pull request should explain why that transfer of authority is legitimate.

## Data and privacy

Do not commit:

- real farmer data;
- personal data;
- credentials;
- API keys;
- access tokens;
- private certificates;
- confidential commercial information.

Demonstration data should normally be synthetic or appropriately anonymised.

Secrets must never be committed to the repository.

## Standards

Where possible, avoid creating project-specific concepts when an appropriate interoperable standard already exists.

Relevant work currently includes:

- Data Food Consortium;
- GS1 EPCIS;
- OpenID Connect;
- PostgreSQL/PostGIS.

Eclipse Dataspace Components (EDC) and NGSI-LD are currently **future-work areas**, rather than core v0.1 dependencies.

## Code quality

Contributions should aim for:

- readable code;
- tests for material behaviour;
- clear naming;
- limited unnecessary dependencies;
- documented interfaces;
- explicit failure handling.

Simple and inspectable solutions are preferred over unnecessary infrastructure complexity.

## Licensing contributions

Unless explicitly stated otherwise, contributions submitted to this repository are provided under the project's Apache License 2.0.

By submitting a contribution, you represent that you have the right to submit that contribution under the project's licence.

The project may introduce a formal Developer Certificate of Origin process as external participation grows.

## Attribution

Please preserve copyright, licence and attribution information required by the project's licence.

For academic and policy use, see `CITATION.cff`.

## Conduct

Participants should engage constructively and professionally.

A formal Code of Conduct may be added as the contributor community develops.

## Questions

For questions that are not security-sensitive, please use GitHub Issues or Discussions where enabled.

Security vulnerabilities should follow `SECURITY.md`.
