# Heat-journal report automation: specification package

Start with [00-overview](00-overview.md), which opens with the executive summary and the requirement-to-test traceability table.

| # | Document |
|---|---|
| 00 | [Overview: summary, traceability, goals, scope, glossary, self-review](00-overview.md) |
| 01 | [Findings from the example files](01-findings.md) |
| 02 | [Domain model, glossary, invariants](02-domain-model.md) |
| 03 | [Architecture](03-architecture.md) |
| 04 | [Functional and non-functional requirements](04-requirements.md) |
| 05 | [Validation and reconciliation rules](05-validation-rules.md) |
| 06 | [API contract and data model](06-api-and-data-model.md) |
| 07 | [Test strategy and traceability](07-test-strategy-and-traceability.md) |
| 08 | [TDD implementation plan](08-tdd-implementation-plan.md) |
| 09 | [Assumptions, open questions, risks](09-assumptions-and-open-questions.md) |

`_evidence/` holds the scripts that produced every number in 01 and the consistency checker `check_spec.py`. Run the checker in CI on every change to `spec/`:

```bash
python3 -I spec/_evidence/check_spec.py
```
