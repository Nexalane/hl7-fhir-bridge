# Planned architecture

[Detailed architecture views](docs/architecture/flows.md).

`transformer` is a JVM library with no Spring imports or network, filesystem or persistence access. It uses HAPI HL7v2 to parse a single ER7 message and HAPI FHIR to build R4 resources. `adapter-spring` owns a local, loopback-bound HTTP demo, request-size/timeout limits, transport errors and logging redaction. Tests invoke the library directly; no service or terminology download is necessary for the supported fixtures.

```mermaid
flowchart LR
  subgraph Local[Local demo boundary]
    A[Original synthetic message] --> B[Spring request guard]
    C[Sanitized result response]
  end
  subgraph Library[Java-only transformer]
    D[HAPI v2 parser] --> E[Version and event gate]
    E --> F[ADT or ORU mapper]
    F --> G[R4 model and structural checks]
  end
  B --> D
  B -->|Guard rejection| C
  G --> C
```

## Transformation contract

- Input is one bounded UTF-8 ER7 message (CR segment separators), with MSH-12 = 2.5.1 and the exact supported message type, trigger and structure in MSH-9. Validate message shape with the matching HAPI model. No implicit version conversion.
- Return either a deterministic collection Bundle with internally resolving references and bounded warning codes, or structured failure codes without source values. Generate local resource identifiers deterministically from synthetic fixture message identity and ordinal, not globally resolvable patient IDs; reject conflicting or missing required identity rather than matching across messages. Adapter: 400 malformed, 413 oversized, 422 unsupported/invalid mapping; no raw messages or stack traces in responses.

| Path | MVP mapping | Explicit limits |
| --- | --- | --- |
| ADT A01 | PID-3 with explicit synthetic namespace becomes Patient.identifier; PID-5 if valid becomes Patient.name; PV1-19 identifies an Encounter pointing to Patient; map supported PV1-2 classes via a small documented lookup; use ADT admission-event Encounter.status = in-progress | Reject absent required identifiers, ambiguous repeats, missing visit or unknown class. No merge, discharge or longitudinal tracking. |
| ORU R01 | PID-3 identifies Patient; each supported OBX becomes Observation with subject reference, coded OBX-3, and recognized OBX-11 status. Support NM as Quantity and ST as string; when present, preserve OBX-6 units as display-only unless coding is explicit and valid. | Reject unsupported value types, unknown status, partial/repeated values and invalid numerics. Include and reference Encounter only with usable visit ID/class and valid PV1-44/PV1-45 timestamps in order (supported finished-visit case); otherwise omit Encounter and warn when visit context was supplied. Never infer a visit from result status. Unmapped nonessential fields produce bounded warnings. |
| Later: DiagnosticReport | Consider one report per unambiguous supported OBR group, referencing only the group's emitted observations | Not in MVP; explicit status/code and grouping rules required. |

Keep time zone and unit semantics faithful. Unknown optional times may be omitted with a warning; never fabricate dates, code systems, values or normalized units. Local R4 structural validation plus tests on the supported subset are not profile, terminology, workflow or clinical conformance. The demo has no persistence or FHIR server writes; leave the service unexposed and enforce synthetic-only use operationally. Shape checks cannot certify that input is synthetic.
