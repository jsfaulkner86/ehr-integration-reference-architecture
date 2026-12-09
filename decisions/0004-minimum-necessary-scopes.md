# 0004. Request the minimum necessary scopes, as narrowly as each server allows

**Status:** Accepted · **Date:** 2026-12 · **Deciders:** Integration architect

## Context

Scopes decide what the app can read. Asking for broad access (`patient/*.read`) makes development easier, but it fails the HIPAA [minimum necessary](https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/minimum-necessary-requirement/index.html) standard in spirit, slows down vendor and customer security reviews, and puts patients off at the consent screen.

SMART App Launch 2.0 introduced finer-grained scopes: separate permissions (`c r u d s`) and optional search-parameter limits, such as restricting `Observation` to the laboratory category. US Core 6.1.0, now the certified floor, expects servers to support category-level scopes. Older or uncertified deployments may still expect SMART 1.0 syntax (`.read`).

## Decision

Request only what lab-results display needs:

| Purpose | SMART 2.0 scope | SMART 1.0 fallback |
|---|---|---|
| Lab results | `patient/Observation.rs?category=http://terminology.hl7.org/CodeSystem/observation-category\|laboratory` | `patient/Observation.read` |
| Lab reports | `patient/DiagnosticReport.rs?category=http://terminology.hl7.org/CodeSystem/v2-0074\|LAB` | `patient/DiagnosticReport.read` |
| Header (name, DOB) | `patient/Patient.r` | `patient/Patient.read` |
| Who is signed in | `openid fhirUser` | `openid fhirUser` |
| Context | `launch` (EHR launch) or `launch/patient` (standalone) | same |

Use `user/` instead of `patient/` only for clinician workflows that truly span patients. Ask for `offline_access` only if a documented feature needs it.

## Options considered

| Option | Pros | Cons |
|---|---|---|
| **Narrowest supported, with fallback (chosen)** | Passes reviews faster; clearer consent; smallest blast radius if a token leaks | The adapter must know each server's scope syntax |
| Broad scopes (`patient/*.read`) | Fewer surprises during development | Over-collection; reviewers push back; patients decline |
| One fixed SMART 1.0 set | Works almost everywhere | Gives up category-level narrowing where it's available |

## Consequences

- **Easier:** security review, customer IT approval and patient trust.
- **Harder:** new features that need new data mean a scope change, which may require re-review with the vendor. Plan scopes with the roadmap.
- **To watch:** the scope set the server *actually granted* (returned in the token response) can be smaller than what was requested. The app must adapt.

## Implementation notes

- Pick the scope syntax from `scopes_supported` in `.well-known/smart-configuration`. The [adapter](../architecture/per-ehr-adapter-layer.md) owns this choice.
- Keep the scope list in configuration under version control, with a one-line justification for each scope. Reviewers will ask.

## References

- [SMART App Launch: scopes and launch context](https://hl7.org/fhir/smart-app-launch/scopes-and-launch-context.html)
- [HHS: HIPAA minimum necessary requirement](https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/minimum-necessary-requirement/index.html)
- [US Core 6.1.0](https://hl7.org/fhir/us/core/STU6.1/)
