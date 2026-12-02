# Nexalane HL7 v2 to FHIR Bridge

**Status: Planned — design and backlog only.** No application, runnable examples, or conformance claims are published here.

A Java toolkit intended to turn a deliberately small subset of HL7 v2.5.1 messages into FHIR R4 (4.0.1) resources. The core transformer is a reusable Java library; Spring Boot provides a thin local demo adapter, not a runtime dependency of the transformer.

| Input | Planned output |
| --- | --- |
| ADT^A01^ADT_A01 | Patient and Encounter |
| ORU^R01^ORU_R01 | Patient and Observation; Encounter only with usable visit context; DiagnosticReport optional after MVP |

The MVP uses original synthetic fixtures only. It is not for patient data, clinical decision-making, production interfaces, or standards certification. Unsupported inputs are rejected rather than silently coerced.

- [Architecture and mapping scope](ARCHITECTURE.md)
- [Roadmap](ROADMAP.md) · [machine-readable backlog](backlog.json)
- [Design decisions](docs/adr/README.md) · [licenses and naming](docs/PROVENANCE.md)

Original repository material is licensed under [Apache-2.0](LICENSE). HL7 and FHIR are marks of HL7 International; this project is independent and is not endorsed by HL7.
