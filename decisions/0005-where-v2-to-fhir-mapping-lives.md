# 0005. HL7 v2-to-FHIR mapping lives upstream, never in the app

**Status:** Accepted · **Date:** 2026-12 · **Deciders:** Integration architect

## Context

Lab results start life as HL7 v2 `ORU^R01` messages. Somewhere they become FHIR. Where that happens decides who owns correctness for clinically significant details: result status, corrections, units, reference ranges and patient matching.

In the default design ([system context](../architecture/system-context.md)), the EHR files the v2 result through its existing interface and exposes it as FHIR. Some products also need results *before* or *outside* the EHR, for example straight from a reference lab to a patient-facing service. Then the product owns a mapping step.

## Decision

1. **Default:** the app reads results from the EHR's FHIR API. The interface engine and the EHR own the v2 mapping, under the health system's governance.
2. **When the product must source results itself:** mapping happens in a **dedicated integration service** that follows the [HL7 v2-to-FHIR](https://build.fhir.org/ig/HL7/v2-to-fhir/) mapping guidance, has its own test suite of v2 messages, and writes FHIR resources the app reads like any other source.
3. **Never** parse HL7 v2 in the user-facing app.

## Options considered

| Option | Pros | Cons |
|---|---|---|
| **EHR / interface engine owns mapping (chosen default)** | One source of truth; existing governance; corrections already handled | The product depends on each site's interface quality |
| **Dedicated integration service (chosen when needed)** | Testable, versioned, reusable; clear ownership | A service to build and validate against real message variants |
| Parse v2 in the app | Fast to prototype | Clinical logic in the UI layer; corrections and identity handled twice; untestable at scale |

## Consequences

- **Easier:** clinical-safety review. The places where meaning can change are few, named and tested.
- **Harder:** where the product owns mapping, it also owns a message test library and regression tests for every variant each lab sends.
- **To watch:** labs differ. One lab's "final" can carry a non-LOINC local code or a non-UCUM unit. The mapping service flags these instead of guessing.

## Implementation notes

- Keep a stable identity per result (filler order number OBR-3 + observation code OBX-3 + sub-ID OBX-4) so a corrected message **updates** the existing resource instead of creating a duplicate. OBX-1 is only a position and can change between messages. See [lab results data flow](../architecture/lab-results-data-flow.md).
- Keep the original v2 message, linked to the resources it produced, for audit and replay.
- The companion repo `hl7v2-lab-results-to-fhir` demonstrates this mapping on synthetic messages.

## References

- [HL7 v2-to-FHIR mapping (HL7)](https://build.fhir.org/ig/HL7/v2-to-fhir/)
- [HL7 Version 2 product brief](https://www.hl7.org/implement/standards/product_brief.cfm?product_id=185)
- [US Core DiagnosticReport for Laboratory Results Reporting](https://hl7.org/fhir/us/core/STU6.1/StructureDefinition-us-core-diagnosticreport-lab.html)
