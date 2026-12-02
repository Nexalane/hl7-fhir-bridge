# Walk through a synthetic HL7 message

This tutorial exercises the **written design**, not a running bridge. The invented records describe a fictional admission and bench-gauge readings; none describe a real person or a clinical result. The examples are original documentation, not upstream examples or validated fixtures. See the [mapping contract](../ARCHITECTURE.md#transformation-contract) for the full scope.

## Trace an admission: ADT A01

The display uses one segment per line for readability. An ER7 payload in the planned contract uses carriage return (`0x0d`, CR) as the segment delimiter, not the Markdown line feed. Keep the empty field positions.

```hl7
MSH|^~\&|BRIDGE-FIXTURE|SIM-LAB|REVIEW|LOCAL|20260102120000+0000||ADT^A01^ADT_A01|SYN-ADT-001|P|2.5.1
EVN|A01|20260102120000+0000
PID|1||SYN-P-ADT-001^^^BRIDGE-FIXTURE^PI||Fixture^Aster
PV1|1|I|||||||||||||||||SYN-V-001^^^BRIDGE-FIXTURE^VN
```

| Follow this source field | Expected mapping under the proposed contract |
| --- | --- |
| MSH-9 = `ADT^A01^ADT_A01` and MSH-12 = `2.5.1` | Select the ADT mapper only after exact version/event and structural checks. |
| PID-3 = `SYN-P-ADT-001^^^BRIDGE-FIXTURE^PI` | Emit a `Patient` with that fictional identifier value and the explicit synthetic namespace. This is not a cross-message match. |
| PID-5 = `Fixture^Aster` | Use the valid name components in `Patient.name`. |
| PV1-19 = `SYN-V-001^^^BRIDGE-FIXTURE^VN`; PV1-2 = `I` | With `I` accepted by the planned class lookup, emit an `Encounter` using the visit identifier and mapped class. The A01 admission event sets `Encounter.status` to `in-progress`. |

**Expected result:** one `collection` Bundle containing Patient and Encounter. Confirm the Encounter subject resolves to the Patient entry **inside the same Bundle**, and that repeat mappings serialize deterministically. The source identifiers above are not prescribed FHIR resource IDs. The exact class lookup, reference encoding, and serialized golden result remain implementation work.

## Trace two bench readings: ORU R01

This message omits PV1 deliberately. A final observation does not establish that a visit took place. The code names and namespace are fictional local values, not clinical terminology.

```hl7
MSH|^~\&|BRIDGE-FIXTURE|SIM-LAB|REVIEW|LOCAL|20260102120100+0000||ORU^R01^ORU_R01|SYN-ORU-001|P|2.5.1
PID|1||SYN-P-ORU-001^^^BRIDGE-FIXTURE^PI||Fixture^Clover
OBR|1||SIM-ORDER-001|GAUGE^Bench gauge^99BRIDGE|||20260102120100+0000
OBX|1|NM|GAUGE^Bench gauge^99BRIDGE||12.5|ticks|||||F
OBX|2|ST|MODE^Bench mode^99BRIDGE||standby||||||F
```

| Evidence | Expected mapping |
| --- | --- |
| MSH-9 / MSH-12 and namespaced PID-3 | Select the ORU mapper; emit one Patient. |
| First OBX: OBX-2 = `NM`, OBX-3 = `GAUGE^Bench gauge^99BRIDGE`, OBX-5 = `12.5`, OBX-6 = `ticks`, OBX-11 = `F` | Emit a coded Observation with `valueQuantity.value` = `12.5` and display unit `ticks`. Do not invent a normalized unit code or system. The expected status for a supported final-result mapping is `final`. |
| Second OBX: OBX-2 = `ST`, OBX-3 = `MODE^Bench mode^99BRIDGE`, OBX-5 = `standby`, OBX-11 = `F` | Emit a second coded Observation with `valueString` = `standby` and the expected final status. Both observations reference this message's Patient entry. |
| No PV1; one OBR group | No Encounter or inferred visit. The OBR groups readings in the input; no `DiagnosticReport` is emitted in the MVP. |

**Expected result:** one `collection` Bundle with Patient and two Observations. A separate visit-positive case would need a usable visit ID and class plus valid, ordered PV1-44 and PV1-45 times. A supplied but unusable ORU visit should be omitted with a warning rather than fabricated. Do not derive a time or clinical meaning from the bench values.

## Check the walkthrough locally

From the repository root, run the linked Python 3 standard-library example. It reads only this Markdown file, reconstructs the CR-delimited demonstration bytes, and checks the named positions. It does not import an HL7 parser, make network calls, or generate FHIR resources.


[Read the complete fixture check](examples/check_fields.py).

```sh
python3 docs/examples/check_fields.py
```

## Failure cases and troubleshooting

| If you observe this | What to check |
| --- | --- |
| The field check fails after a local edit | Check leading and interior empty fields, not just values. Non-MSH segments use normal field indexes after the segment name; MSH counts the delimiter as MSH-1. Keep the display line breaks separate from the reconstructed CR bytes. |
| A well-formed message declares `2.4`, not `2.5.1` | The planned adapter reports `422` for unsupported input. No silent version conversion. This is a future negative test, not a result of the snippet. |
| An A01 has no PV1-19 or gives an unmapped class | The planned mapper fails rather than guessing an identity or class. No successful Bundle should emerge from that case. |
| An NM observation has OBX-5 = `not-a-number` | The planned mapper rejects it; it does not invent a zero or turn it into an ST observation. |
| A request is malformed or too large | The planned transport split is `400` for malformed input and `413` for oversized input. Do not expect raw message values or a stack trace in diagnostics. |
| You want to start Spring or POST a message | There is no build target, endpoint, or listener today. Use the inspection above and follow the [implementation roadmap](../ROADMAP.md). |

When implementing this design, record golden serialized output, internal reference checks, negative fixture tests, and local R4 structural validation. Verify that diagnostics do not leak input. These checks are [planned acceptance criteria](../backlog.json), not results or conformance claims.
