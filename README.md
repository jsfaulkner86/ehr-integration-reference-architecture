# EHR Integration Reference Architecture

[![Checks](https://github.com/jsfaulkner86/ehr-integration-reference-architecture/actions/workflows/checks.yml/badge.svg)](https://github.com/jsfaulkner86/ehr-integration-reference-architecture/actions/workflows/checks.yml)
[![License: CC BY 4.0](https://img.shields.io/badge/license-CC%20BY%204.0-blue.svg)](LICENSE)
[![FHIR R4](https://img.shields.io/badge/FHIR-R4%204.0.1-orange.svg)](https://hl7.org/fhir/R4/)
[![SMART App Launch 2.0](https://img.shields.io/badge/SMART%20App%20Launch-2.0-orange.svg)](https://hl7.org/fhir/smart-app-launch/)
[![US Core 6.1.0](https://img.shields.io/badge/US%20Core-6.1.0-orange.svg)](https://hl7.org/fhir/us/core/STU6.1/)

**Delivering lab results into Epic, athenahealth and eClinicalWorks with SMART on FHIR and HL7 v2.**

This is a vendor-neutral reference architecture for one of the most common integration problems in healthcare: getting lab results from the lab system to the clinician and the patient, inside the EHR they already use. It is written from the architect's chair. It covers the decisions, the trade-offs, the delivery plan, and the places these projects tend to slip.

## Who this is for

CTOs, product and engineering leads, and integration teams who are planning or rescuing an EHR integration and want to see the reasoning, not just the code.

## The problem

A lab result has to travel a long way. It starts as an HL7 v2 `ORU^R01` message from a lab information system and becomes FHIR `DiagnosticReport` and `Observation` resources. It's read by a SMART on FHIR app that launches inside three different EHRs, each with its own registration process, scopes, quirks and review timeline. Every hop has a standard, and every standard leaves room for interpretation.

```mermaid
flowchart LR
    LIS[Lab system] -- "HL7 v2 ORU^R01" --> IE[Interface engine]
    IE -- "FHIR R4 / US Core" --> EHR[(EHR FHIR server)]
    EHR -- "SMART on FHIR" --> APP[Lab results app]
    APP --> CL[Clinician]
    APP --> PT[Patient]
```

## What's inside

| Folder | What you'll find |
|---|---|
| [`architecture/`](architecture/) | System context, SMART launch sequences, lab-result data flow, per-EHR adapter layer |
| [`decisions/`](decisions/) | Architecture decision records: one page per decision, with the options considered |
| [`playbook/`](playbook/) | Epic vs athenahealth vs eCW comparison, registration checklists, go-live readiness |
| [`delivery/`](delivery/) | Phased delivery plan, team roles, risk register |
| [`security-compliance.md`](security-compliance.md) | HIPAA considerations, threat model, PHI handling |
| [`testing-strategy.md`](testing-strategy.md) | Sandboxes, synthetic data, conformance testing |

## Standards this builds on

- [HL7 FHIR R4](https://hl7.org/fhir/R4/) and [US Core](https://hl7.org/fhir/us/core/)
- [SMART App Launch](https://hl7.org/fhir/smart-app-launch/)
- [HL7 v2-to-FHIR mapping](https://build.fhir.org/ig/HL7/v2-to-fhir/)
- [ONC standardized API certification, §170.315(g)(10)](https://www.healthit.gov/test-method/standardized-api-patient-and-population-services)
- [DirectTrust](https://directtrust.org/) secure messaging, as a push-delivery alternative
- [ONC Inferno](https://inferno.healthit.gov/) for conformance testing

## Demos

Two small, runnable demos prove the designs work:

- [**`smart-on-fhir-launch-demo`**](https://github.com/jsfaulkner86/smart-on-fhir-launch-demo): a SMART app (EHR and standalone launch, PKCE required) that shows a synthetic patient's lab results with the display rules from this architecture. [Launch the live demo](https://launch.smarthealthit.org/?launch_url=https%3A%2F%2Fjsfaulkner86.github.io%2Fsmart-on-fhir-launch-demo%2Flaunch.html).
- [**`hl7v2-lab-results-to-fhir`**](https://github.com/jsfaulkner86/hl7v2-lab-results-to-fhir): converts synthetic HL7 v2 lab messages into FHIR, with corrected results updating the original. Try it in your browser with one click (GitHub Codespaces).
- [**`ehr-mcp`**](https://github.com/jsfaulkner86/ehr-mcp): a FHIR R4 data layer with SMART on FHIR auth for multi-agent AI systems.

## Roadmap

- **Now:** record the SMART demo against the Epic, athenahealth and eClinicalWorks sandboxes. Both demos are published.
- **Ongoing:** keep the [EHR comparison matrix](playbook/ehr-comparison-matrix.md) in step with vendor documentation. Each cell links its source, and corrections are welcome (see [Contributing](CONTRIBUTING.md)).

Changes are recorded in the [changelog](CHANGELOG.md).

## Contributing and security

Corrections backed by a public source are welcome: see [CONTRIBUTING.md](CONTRIBUTING.md). Report security concerns privately as described in [SECURITY.md](SECURITY.md). This repository never contains patient data.

## About the author

**John Faulkner, EHR Integration Solution Architect.** I lead SMART on FHIR and HL7 integration work across Epic, athenahealth and eClinicalWorks, as architect and technical lead for development teams. I have 14 years of experience in Epic environments.

[LinkedIn](https://linkedin.com/in/johnathonfaulkner) · [GitHub](https://github.com/jsfaulkner86)

Everything here is vendor-neutral and uses only public documentation, public sandboxes and synthetic data. Vendor names are used for factual reference only and don't imply endorsement.

---

License: documentation [CC BY 4.0](LICENSE), tools [MIT](tools/LICENSE).
