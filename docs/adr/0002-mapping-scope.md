# ADR 0002: Limit MVP to two events and fail explicitly

**Status:** Proposed

**Decision:** Accept only v2.5.1 ADT A01 and ORU R01, mapping to a deterministic FHIR R4 collection Bundle; defer DiagnosticReport. Return structured, source-value-free diagnostics when a required mapping would be ambiguous.

**Alternatives:** A best-effort mapper would return more output but can hide missing context. Starting with a broad transformation engine or transactional Bundle would introduce site configuration, state and write semantics beyond an isolated demo.

**Consequences:** A small synthetic corpus can exercise all supported paths; unsupported use cases intentionally fail, and no implication of clinical usability or real-world interoperability follows from passing fixture tests.
