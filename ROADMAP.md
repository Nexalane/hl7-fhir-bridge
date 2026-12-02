# Roadmap

All milestones are **planned**; there are no dates or completion claims. Implementation starts after scope and dependency checks.

| Milestone ID | Deliverable | Exit gate |
| --- | --- | --- |
| foundation | Java module boundaries, mapping contract, original fixture plan | Module dependency check, artifact-level license inventory, and documented input/output rules |
| mvp | ADT and ORU mappings plus a local Spring adapter | Golden and negative tests; R4 validation on supported examples; no payload logging; synthetic-only caveat demonstrated |
| extension | Optional DiagnosticReport and an assessment of further mappings | Explicit grouping rules, R4 reference tests and a separate scope decision; not part of MVP |

Out of scope: MLLP, ACK generation, site-specific Z segments, production deployment, patient matching, clinical terminology translation, FHIR server writes and compliance certification. See [backlog.json](backlog.json) for issue-level dependencies and gates.
