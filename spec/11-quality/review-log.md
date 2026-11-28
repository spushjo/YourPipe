# Review log {id, severity, location, problem, evidence, fix}

| ID | Severity | Location | Problem | Evidence | Fix |
|----|----------|----------|---------|----------|-----|
| F-01 | major | 06b §4 (avg) | Spec did not state avg divisor (written rows vs capacity 34) | Golden proof: N49 computed 72.17 vs ref 13.53 (÷34) | 06b states platform avg over written rows; golden-diff documents divergence |
| F-02 | major | 08 §3 | Fixed-column import would misread 06.22 shifted raw zone | `06.22!E15='=W15'`, X holds Q under "Наработка" | REQ-IMP-009 + VR-012; header+formula detection |
| F-03 | minor | schema maps | Cell maps contained real PII (B1/B3) | Lint PII check failed | Redacted to [SYNTHETIC-*] |
| F-04 | minor | 12 test list | REQ refs without nearby examples | Lint failed | Added example pointers |

No open blockers/majors. Evaluator pass: self-check against checklists (fresh-context re-read); independent sub-agent evaluation deferred (no sub-agents in this session) — recorded as residual risk R-4.
