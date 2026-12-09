# 0001. SMART on FHIR as the integration surface, not proprietary vendor APIs

**Status:** Accepted · **Date:** 2026-12 · **Deciders:** Integration architect

## Context

The product delivers lab results to clinicians and patients inside three EHRs: Epic, athenahealth and eClinicalWorks. Each vendor offers a different set of ways to integrate: proprietary APIs, partner and marketplace programs, HL7 v2 interfaces, and standards-based FHIR APIs.

Building against three proprietary surfaces means three codebases, three security models and three sets of review processes, all growing apart over time. Meanwhile, the 21st Century Cures Act and ONC's certification rule require certified EHRs to offer a **standardized API** ([§170.315(g)(10)](https://www.healthit.gov/test-method/standardized-api-patient-and-population-services)) built on FHIR R4 and SMART App Launch. That gives us a common surface across all three vendors that's backed by regulation.

## Decision

The app integrates through **SMART on FHIR**: it launches with SMART App Launch and reads results through each EHR's certified FHIR R4 API. HL7 v2 `ORU^R01` stays as the way results *enter* the EHR, because the EHR is the system of record. **Direct secure messaging** is kept as a fallback for pushing results to recipients the app can't reach. Proprietary APIs are used only for a gap a standard can't fill, and each such use gets its own decision record.

## Options considered

| Option | Pros | Cons |
|---|---|---|
| **SMART on FHIR (chosen)** | One codebase across vendors; certification-backed; launches in the clinician's workflow with patient context; OAuth 2.0 security model | Certified scope is mostly read-only; vendor support for optional features varies; each vendor still has its own registration |
| Proprietary vendor APIs | Deepest features, including write-back and workflow hooks | Three codebases; contractual and partner-program dependencies; vendor lock-in; harder to staff |
| HL7 v2 only, point to point | Universal for lab results; mature interface engines | No in-app experience; no patient-facing path; every site needs its own interface build |
| Direct secure messaging ([DirectTrust](https://directtrust.org/)) | Trusted push delivery between organizations; wide network reach | A document lands in an inbox, not in context; not a launchable app experience |

## Consequences

- **Easier:** adding a fourth EHR means a new configuration and testing, not a new integration. Security reviews can point to the published SMART and OAuth specifications.
- **Harder:** anything beyond certified read access, such as writing results back or acknowledging them, needs vendor-specific work. Each case gets its own decision record.
- **To watch:** vendors support *optional* SMART and US Core features to different degrees. The app must discover capabilities at runtime instead of assuming them (see [0002](0002-fhir-r4-us-core-baseline.md)).

## Implementation notes

- "Standards-based" isn't the same as "identical." Plan for a thin **per-EHR adapter layer** for configuration, scopes and known differences, so the core app stays vendor-neutral.
- Registering with each vendor is a project in its own right, with its own lead time. Start registrations during discovery, not after the build.
- Keep the HL7 v2 results interface and the SMART app owned by the same architect. Most "the app shows the wrong result" problems start upstream, in how the v2 message was mapped.

## References

- [SMART App Launch](https://hl7.org/fhir/smart-app-launch/) (HL7)
- [HL7 FHIR R4](https://hl7.org/fhir/R4/)
- [ONC §170.315(g)(10) Standardized API for patient and population services](https://www.healthit.gov/test-method/standardized-api-patient-and-population-services)
- [ONC Cures Act Final Rule](https://www.healthit.gov/topic/oncs-cures-act-final-rule)
- [DirectTrust](https://directtrust.org/)
- Vendor developer programs: [Epic on FHIR](https://fhir.epic.com/), [athenahealth developer portal](https://docs.athenahealth.com/api/), [eClinicalWorks FHIR](https://fhir.eclinicalworks.com/)
