# 0002. FHIR R4 with US Core as the baseline, discovered at runtime

**Status:** Accepted · **Date:** 2026-12 · **Deciders:** Integration architect

## Context

Having chosen SMART on FHIR ([0001](0001-smart-on-fhir-over-proprietary-apis.md)), we still have to decide *which* FHIR. FHIR R4, R4B and R5 all exist, and US Core has several published versions. Certified EHRs don't all move at the same speed.

ONC certification fixes a floor. The (g)(10) standardized API requires **FHIR R4** and **US Core**, and ONC's HTI-1 rule moved that floor to **US Core 6.1.0** (aligned with USCDI v3) and **SMART App Launch 2.0** for certified products. In practice, each customer site runs whatever version its EHR has upgraded to, so two sites on the same vendor can behave differently.

## Decision

Build to **FHIR R4 (4.0.1)** and the **US Core lab profiles**: [US Core Laboratory Result Observation](https://hl7.org/fhir/us/core/STU6.1/StructureDefinition-us-core-observation-lab.html) and [US Core DiagnosticReport for Laboratory Results Reporting](https://hl7.org/fhir/us/core/STU6.1/StructureDefinition-us-core-diagnosticreport-lab.html). Treat US Core 6.1.0 as the expected baseline, but **discover what each server supports at runtime** instead of hard-coding it.

## Options considered

| Option | Pros | Cons |
|---|---|---|
| **R4 + US Core, runtime discovery (chosen)** | Matches the certified floor at every vendor; works across sites on different upgrade versions | More logic than assuming a single version |
| R4 + one pinned US Core version | Simpler code and tests | Breaks at sites that are ahead of or behind the pinned version |
| R5 | Newer resource model | Not the certified baseline; little production support in US EHRs |
| Vendor-specific resource extensions | Extra data some vendors expose | Ties the app to one vendor; defeats [0001](0001-smart-on-fhir-over-proprietary-apis.md) |

## Consequences

- **Easier:** one data model for lab results across all three EHRs. US Core gives a shared meaning for `category = laboratory`, LOINC codes, status and reference ranges.
- **Harder:** the app has to handle *optional* elements that may be missing, such as reference ranges, interpretation codes and specimen details, and show "not provided" rather than fail.
- **To watch:** how each EHR handles result **status** (`preliminary`, `final`, `amended`, `corrected`, `cancelled`) is the most common source of clinically significant display errors. It's covered in the playbook and the risk register.

## Implementation notes

- At launch, read `[base]/.well-known/smart-configuration` (supported scopes, PKCE methods, endpoints) and `[base]/metadata` (the CapabilityStatement: supported resources, profiles and search parameters). Cache both per site, and let the per-EHR adapter decide what the app can rely on.
- Query by category: `Observation?patient={id}&category=laboratory`, and `DiagnosticReport?patient={id}&category=LAB`. Don't depend on search parameters the CapabilityStatement doesn't list.
- Show the value **with its units and reference range exactly as sent**. Never convert units or re-derive abnormal flags in the app. Normalization belongs upstream, where it can be governed.
- Test with [ONC Inferno](https://inferno.healthit.gov/) against public sandboxes, so the team sees how a certified server is supposed to behave before meeting a real one.

## References

- [HL7 FHIR R4](https://hl7.org/fhir/R4/)
- [US Core Implementation Guide](https://hl7.org/fhir/us/core/), [US Core 6.1.0](https://hl7.org/fhir/us/core/STU6.1/)
- [SMART App Launch](https://hl7.org/fhir/smart-app-launch/)
- [ONC HTI-1 Final Rule](https://www.healthit.gov/topic/laws-regulation-and-policy/health-data-technology-and-interoperability-certification-program)
- [USCDI](https://www.healthit.gov/isa/united-states-core-data-interoperability-uscdi)
- [LOINC](https://loinc.org/)
