# Licensing and public naming

Primary-source check: 2026-12-02. These are upstream licenses as observed, not a pinned dependency or container-image audit. The [official Apache-2.0 text](https://www.apache.org/licenses/LICENSE-2.0.txt) licenses this project's original work only.

| Planned or evaluated component | Upstream evidence |
| --- | --- |
| Spring Boot | [Apache-2.0](https://github.com/spring-projects/spring-boot/blob/main/LICENSE.txt) |
| HAPI FHIR | [Apache-2.0](https://github.com/hapifhir/hapi-fhir/blob/master/LICENSE.txt) |
| HAPI HL7v2 | [Dual MPL-1.1 / GPLv3](https://hapifhir.github.io/hapi-hl7v2/license.html); verify exact core and v2.5.1 structure artifact terms before distributing |
| .NET alternative: Firely .NET SDK | [BSD-3-Clause](https://github.com/FirelyTeam/firely-net-sdk/blob/develop/LICENSE) |
| .NET alternative: nHapi | [MPL-2.0](https://github.com/nHapiNET/nHapi/blob/master/LICENSE) |

[HL7's IP policy](https://www.hl7.org/legal/ippolicy.cfm) governs access and reuse of HL7 v2 material; do not treat availability as permission to republish text, tables or examples. [FHIR R4 license and legal terms](https://hl7.org/fhir/R4/license.html) identify CC0 for the specification document while reserving trademark considerations and third-party rights. No standards, terminology or example assets are vendored. Keep original synthetic examples separate from upstream artifacts and review the exact packages (including validation data) and redistribution terms before release.

Use the descriptive slug scoped to [Nexalane/hl7-fhir-bridge](https://github.com/Nexalane/hl7-fhir-bridge). GitHub also returns [other exact-slug repositories](https://github.com/BrutalOverkill/hl7-fhir-bridge) and existing [InteropBridge uses](https://github.com/Gitdigital-products/interopbridge); avoid InteropBridge as a brand. Repository searches are not trademark clearance. Keep HL7/FHIR references descriptive, without logos or implied endorsement; confirm HL7 trademark permissions before using its marks as a standalone product name or logo.
