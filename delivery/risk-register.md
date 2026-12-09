# Risk register

Likelihood and impact: **H** high · **M** medium · **L** low. Review this at every phase gate.

| ID | Risk | L | I | Mitigation | Owner | Source |
|---|---|---|---|---|---|---|
| R01 | Vendor or customer approval for production takes longer than the build | H | H | Start registration in discovery; secure a sponsor site per EHR; track as its own workstream ([phased delivery](phased-delivery.md)) | Architect | [Comparison matrix](../playbook/ehr-comparison-matrix.md) |
| R02 | A needed API turns out to be non-certified or contract-required | M | H | Map every call to certified APIs in discovery; record any exception in a decision record | Architect | [athena Certified APIs](https://docs.athenahealth.com/api/guides/certified-apis), [eCW portal](https://fhir.eclinicalworks.com/ecwopendev/) |
| R03 | Requested scopes rejected or narrowed at review or consent | M | M | Minimum-necessary scope list with justifications; adapt to the granted scope ([0004](../decisions/0004-minimum-necessary-scopes.md)) | Architect | [SMART scopes](https://hl7.org/fhir/smart-app-launch/scopes-and-launch-context.html) |
| R04 | Corrected or amended results shown as separate results, or not shown as corrected | M | H | Stable result identity upstream; correction badges; tests for every status ([data flow](../architecture/lab-results-data-flow.md)) | Architect + site integration | [HL7 v2-to-FHIR](https://build.fhir.org/ig/HL7/v2-to-fhir/) |
| R05 | Units missing or not UCUM; local codes instead of LOINC | H | M | Show values exactly as sent; flag non-standard codes upstream; no conversion in the app ([0005](../decisions/0005-where-v2-to-fhir-mapping-lives.md)) | Site integration | [US Core lab Observation](https://hl7.org/fhir/us/core/STU6.1/StructureDefinition-us-core-observation-lab.html) |
| R06 | Token expires mid-session; no refresh token for the client type | M | M | Confidential client with refresh where supported; fail closed to re-launch ([0003](../decisions/0003-public-vs-confidential-client-pkce.md)) | Developers | [Epic OAuth docs](https://fhir.epic.com/Documentation?docId=oauth2) |
| R07 | Sandbox behavior differs from a site's production version | H | M | Capture production discovery documents at each site; pilot one site per EHR before scale-out ([0002](../decisions/0002-fhir-r4-us-core-baseline.md)) | Architect | Industry |
| R08 | Optional US Core elements (reference range, interpretation) missing | M | M | Display "not provided"; never derive flags in the app | Developers | [US Core 6.1.0](https://hl7.org/fhir/us/core/STU6.1/) |
| R09 | Embedded (iframe) launch breaks cookies or sessions | M | M | Test `SameSite` settings in each vendor's embedding during sandbox phase ([0006](../decisions/0006-token-and-session-storage.md)) | Developers | Industry |
| R10 | A site disables the app or access is revoked without notice | L | M | Monitor for authorization failures per site; alert the delivery lead | Delivery lead | [athena Certified APIs](https://docs.athenahealth.com/api/guides/certified-apis) |
| R11 | Wrong-patient display (proxy access, context switch) | L | H | One session per launch; patient name always shown; context only from the token response | Architect | [SMART App Launch](https://hl7.org/fhir/smart-app-launch/) |
| R12 | PHI exposed in logs, URLs or analytics | L | H | No PHI or tokens in logs or URLs; review analytics tooling ([security](../security-compliance.md)) | Security lead | [HHS HIPAA Security Rule](https://www.hhs.gov/hipaa/for-professionals/security/index.html) |
