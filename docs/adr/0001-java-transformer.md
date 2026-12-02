# ADR 0001: Use a Java-only core with a Spring adapter

**Status:** Proposed

**Decision:** Use Java, HAPI HL7v2 and HAPI FHIR in the core. Put HTTP and operational concerns in a Spring Boot module that depends on the transformer, never the reverse.

**Alternatives:** A Spring-only application is easy to bootstrap but imposes a container on library users and makes contract testing harder. .NET with Firely .NET SDK (BSD-3-Clause) and nHapi (MPL-2.0) is viable and has a similarly separable design; it is not chosen because Java/HAPI is the intended ecosystem. HAPI HL7v2 is not Apache-2.0 like HAPI FHIR; upstream offers MPL-1.1 and GPLv3 alternatives. Evaluate the MPL route for the exact artifacts before distribution. A custom parser saves a dependency but increases edge-case and maintenance risk.

**Consequences:** One-way module references and fixed fixtures are straightforward to test. Binary redistribution is gated on an exact artifact inventory, selected license terms and a notices/source-obligations review. See [provenance](../PROVENANCE.md).
