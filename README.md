![Nexalane HL7 v2 to FHIR Bridge — from a synthetic HL7 message to a local FHIR R4 Bundle](docs/assets/hero.svg)

# Nexalane HL7 v2 to FHIR Bridge

[![Stage: Design only](docs/assets/status.svg)](ARCHITECTURE.md)

**Status: Design and backlog only.** There is no Java build, transformer, HTTP service, or conformance result in this repository. You can [walk through a synthetic message](docs/synthetic-walkthrough.md) today without starting a service.

This project designs a small Java library that maps two specific HL7 v2.5.1 events to FHIR R4 (4.0.1). Its core design choice: keep parsing and mapping in a Java-only library so integration developers can exercise the same contract with or without a Spring Boot demo.

## Try the documentation fixture

From the repository root with Python 3 (no install, service or network):

```sh
python3 docs/examples/check_fields.py
```

Expect a confirmation that both messages have the documented field positions and CR separators. This checks the examples, not FHIR output.

## Start here

1. **Integration developers:** [Trace a synthetic message](docs/synthetic-walkthrough.md#trace-an-admission-adt-a01) from named ER7 fields to the expected FHIR resources. A Python 3 snippet checks field positions and segment separators, not standards conformance.
2. **Implementers:** Read the [transformation contract](ARCHITECTURE.md#transformation-contract), then check [the roadmap](ROADMAP.md) and [backlog](backlog.json) for the module, dependency review, and fixture gates.
3. **Reviewers:** Start with the [architecture decisions](docs/adr/README.md) and the [failure cases in the walkthrough](docs/synthetic-walkthrough.md#failure-cases-and-troubleshooting). Review [upstream licensing and naming](docs/PROVENANCE.md) before proposing a distributable dependency.

## Planned input and output

| HL7 v2.5.1 event | Planned FHIR R4 output | What it will not do |
| --- | --- | --- |
| `ADT^A01^ADT_A01` | `Patient` and `Encounter` | No patient matching or longitudinal visit updates |
| `ORU^R01^ORU_R01` | `Patient` and supported `Observation` resources; `Encounter` only when visit details satisfy the mapping rules | No inferred visit; `DiagnosticReport` is deferred beyond MVP |

A successful transformation returns a FHIR **collection** Bundle with internal references, not a transaction Bundle or a FHIR server write. An unsupported or ambiguous required mapping is rejected rather than silently coerced.

## How the planned pieces fit together

![Planned bridge flow: synthetic ER7 through a local adapter and Java-only parser, event gate and mapper, ending in an R4 collection Bundle or sanitized failure](docs/assets/transform-flow.svg)

1. A developer supplies one original synthetic UTF-8 ER7 message. The optional local Spring adapter owns request and time limits and reports transport errors. Library tests bypass it.
2. The Java-only transformer parses with HAPI HL7v2, checks the exact version, event and shape, and maps the supported fields using HAPI FHIR R4. It has no network, filesystem, clock, or database dependency.
3. A successful response contains the collection Bundle and may include bounded warnings. Rejections carry structured diagnostics without raw source values or stack traces. Local structural checks do not prove terminology, profile, workflow, or clinical conformance.

Use original fictional data only. Do not send patient records, anonymized extracts, or production messages. No MLLP, ACK generation, site-specific Z segments, production deployment, or clinical decision-making is in scope.

## License and name

Original repository material is licensed under [Apache-2.0](LICENSE). See [provenance](docs/PROVENANCE.md) for separate upstream terms, including the HAPI HL7v2 artifact review gate. HL7 and FHIR are marks of HL7 International; this project is independent and is not endorsed by HL7.

[Contribute](https://github.com/Nexalane/.github/blob/main/CONTRIBUTING.md) · [Report a security concern](https://github.com/Nexalane/.github/blob/main/SECURITY.md) · [About Nexalane](https://minh-vuong.de/nexalane/)
