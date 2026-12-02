# Contributor and agent guide

- Treat this tree as planning material. Do not mark a feature implemented until its acceptance checks have passed; update the roadmap, architecture and backlog together when scope changes.
- Keep parsing and mapping in the Java-only transformer. Keep Spring, networking, time generation and storage outside it. Prefer pure functions and explicit, typed diagnostics over inferred values.
- Use original fictional messages and invented identifiers only. Never commit real records, copied standards examples, token values, or raw message dumps. Treat even supposedly anonymized records as out of scope.
- Test any mapping change with positive and negative synthetic cases, R4 validation and deterministic serialization assertions; document unsupported fields and behavior.
- Before release, pin dependencies and review effective transitive licenses, notices, generated artifacts and trademark usage. Do not add a dependency, terminology package or sample corpus with unclear rights.
- Keep issue IDs stable; add tests, docs and security notes to each issue. Do not open or publish issues automatically from the backlog.
