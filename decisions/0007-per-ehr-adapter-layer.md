# 0007. A per-EHR adapter layer, not a lowest-common-denominator app

**Status:** Accepted · **Date:** 2026-12 · **Deciders:** Integration architect

## Context

Even on certified FHIR APIs, Epic, athenahealth and eClinicalWorks deployments differ in their registration models, supported scope syntax, optional US Core elements, paging, refresh-token rules and embedding behavior. Each customer site also sits at its own upgrade level.

There are two ways to cope. Use only what *every* server supports, or isolate the differences in one well-defined layer.

## Decision

Build a **per-EHR adapter layer** behind one interface (see [per-EHR adapter layer](../architecture/per-ehr-adapter-layer.md)). The core app stays vendor-neutral. Each adapter handles discovery, scope selection, normalization of vendor-specific variations into the US Core shape, and an explicit list of known gaps. Per-site configuration holds identifiers and feature flags.

## Options considered

| Option | Pros | Cons |
|---|---|---|
| **Adapter layer (chosen)** | Uses each EHR's strengths; differences are visible and testable; new EHR = new adapter | More components to test |
| Lowest common denominator | Simplest code | The product is held back by the weakest deployment; still breaks on subtle differences |
| Separate app per EHR | Fully tailored | Three products to maintain; features drift apart |

## Consequences

- **Easier:** onboarding a new EHR or a new site. The work is scoped to one adapter and one config file.
- **Harder:** keeping adapters honest. Every quirk needs a test built from a sandbox response.
- **To watch:** adapters growing business logic. If an adapter decides *what to show*, that logic belongs in the core app.

## Implementation notes

- Interface methods: `discover()`, `scopesFor(context)`, `normalize(bundle)`, `knownGaps()`. Anything else needs a design discussion.
- Feature flags are per site, not per vendor. Two sites on the same EHR can differ.
- Every adapter quirk is documented in the [comparison matrix](../playbook/ehr-comparison-matrix.md) with a public source.

## References

- [SMART App Launch: conformance and capabilities](https://hl7.org/fhir/smart-app-launch/conformance.html)
- [FHIR R4 CapabilityStatement](https://hl7.org/fhir/R4/capabilitystatement.html)
- Vendor developer programs: [Epic on FHIR](https://fhir.epic.com/), [athenahealth](https://docs.athenahealth.com/api/), [eClinicalWorks FHIR](https://fhir.eclinicalworks.com/)
