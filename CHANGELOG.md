# Changelog

All notable changes to this project are recorded here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- Delivery timeline now shows milestones, seven decision gates (G0–G6) and the critical path.
- Decision-gate table: what each gate decides, who decides, the evidence required, and which decision records it settles.
- Decision index shows the gate at which each record must be accepted.

### Changed

- Demos: linked the published [`smart-on-fhir-launch-demo`](https://github.com/jsfaulkner86/smart-on-fhir-launch-demo) with its live demo.
- Demos: linked the published [`hl7v2-lab-results-to-fhir`](https://github.com/jsfaulkner86/hl7v2-lab-results-to-fhir) converter.

## [0.1.0] - 2026-12-09

### Added

- README with the lab-results problem statement and system overview diagram.
- Architecture views: system context, SMART EHR launch, SMART standalone launch, lab results data flow, per-EHR adapter layer.
- Decision records 0001–0007: SMART on FHIR over proprietary APIs, FHIR R4 + US Core baseline, confidential client with PKCE, minimum necessary scopes, where v2-to-FHIR mapping lives, token and session storage, per-EHR adapter layer.
- Playbook: Epic, athenahealth and eClinicalWorks comparison matrix with sources, per-vendor registration checklists, go-live readiness checklist.
- Delivery: phased delivery plan, team roles (RACI), risk register.
- Security and compliance overview, testing strategy.
- Checks: link validation, Mermaid rendering, and the identifier-scrub tool's tests.
- Contributor guide, security policy, code of conduct, issue forms.

[Unreleased]: https://github.com/jsfaulkner86/ehr-integration-reference-architecture/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/jsfaulkner86/ehr-integration-reference-architecture/releases/tag/v0.1.0
