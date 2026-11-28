# Risk register

| ID | Risk | Likelihood | Impact | Mitigation |
|----|------|-----------|--------|------------|
| R-1 | 3x-ui GPL-3.0 / personal-use: copying code/assets would breach licence | Low | High | Patterns only (C2); no code/assets copied; this spec is the record |
| R-2 | OOXML patching bugs break C3/C4 (repair prompt) | Medium | High | Fidelity suite (S0) + golden structural diff; `fullCalcOnLoad` |
| R-3 | Other report formats (A10) differ more than F-1..F-3 assume | Medium | Medium | General binding kinds; synthetic fixtures; re-open ADR on real samples |
| R-4 | No independent evaluator sub-agents available this session | High | Medium | Lint + golden proof as mechanical gates; recommend independent review before build |
| R-5 | М1/V1 conflation (D10) baked into new reports | Medium | Medium | `legacy_mass_equals_volume` flag + VR-011 warning (A3) |
| R-6 | CGO SQLite on Windows (MinGW) complicates office-PC install | Low | Medium | Document toolchain (CONTRIBUTING pattern); Docker alternative |
