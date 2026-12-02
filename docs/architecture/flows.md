# HL7–FHIR — target architecture views

The [architecture overview](../../ARCHITECTURE.md) specifies supported transformations and limits. These are plans, not a deployed system.

### System context

```mermaid
flowchart LR
  Dev([Integration developer]) -->|Runs synthetic fixtures only| App[Local HL7 FHIR Bridge]
  App -->|Inspects sanitized Bundle or errors| Dev
  Notes[External clinical systems not connected] -. Outside MVP .- App
```

### Container and component boundaries

```mermaid
flowchart LR
  User([Developer or test]) -->|Loopback REST| HTTP[Spring adapter]
  User -->|Direct library call in tests| Gate[Java transformer API]
  subgraph Core[Java library no I/O]
  Gate --> P[HAPI v2 parser]
  P --> V[Version and structural guard]
  V --> M[ADT and ORU mappers]
  M --> R[HAPI FHIR R4 assembler]
  end
  HTTP --> Gate
  R --> HTTP
```

### ADT A01 sequence

```mermaid
sequenceDiagram
  participant F as Synthetic fixture
  participant T as Java transformer
  participant P as HAPI parser
  participant B as FHIR assembler
  F->>T: submit ADT A01 HL7 2.5.1
  T->>P: parse and validate event plus IDs
  P-->>T: PID and PV1 fields
  T->>B: map Patient and Encounter
  B-->>F: collection Bundle or bounded failure
```

### ORU R01 sequence

```mermaid
sequenceDiagram
  participant F as Synthetic fixture
  participant T as Java transformer
  participant P as HAPI parser
  participant B as FHIR assembler
  F->>T: submit ORU R01 HL7 2.5.1
  T->>P: parse PID, OBR and OBX groups
  P-->>T: supported groups and codes
  T->>B: create Patient and compatible Observations
  B-->>F: collection Bundle, optional visit context
```

### Validation and failure handling

```mermaid
flowchart TD
  A[Input bound and encoding check] -->|accept| B[Version, event and required shape]
  B -->|accept| C[R4 resource IDs and references]
  C -->|valid| D[Bundle with bounded warning codes]
  A -->|malformed or too large| E[400 or 413 Problem Details]
  B -->|unsupported or invalid| F[422 Problem Details]
  C -->|unsupported or invalid| F
  E --> G[Correlation ID and safe error code only]
  F --> G
```
