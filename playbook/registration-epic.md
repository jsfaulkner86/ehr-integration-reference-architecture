# Registration checklist: Epic

*Sources: [Epic on FHIR](https://fhir.epic.com/), [OAuth 2.0 documentation](https://fhir.epic.com/Documentation?docId=oauth2), [sandbox test data](https://fhir.epic.com/Documentation?docId=testpatients). Check them for current steps.*

## Prerequisites

- [ ] Decide the audience: clinician (EHR launch), patient (standalone launch through the patient portal), or both. Each needs its own client registration.
- [ ] Final list of FHIR APIs the app calls, matching the scopes in [0004](../decisions/0004-minimum-necessary-scopes.md).
- [ ] Redirect URIs per environment (no wildcards) and the launch URL for EHR launch.
- [ ] Key pair generated and the public key ready to publish (JWKS URL or upload), per [0003](../decisions/0003-public-vs-confidential-client-pkce.md).

## Steps

1. [ ] Create a developer account on Epic on FHIR and register a **non-production client** for each audience.
2. [ ] Select only the APIs the app needs. Turn on refresh tokens if a documented feature requires them (they need JWT client authentication).
3. [ ] Test against the public sandbox using the published test patients and portal users.
4. [ ] Run [ONC Inferno](https://inferno.healthit.gov/) SMART and US Core tests against a reference server, so differences you see in Epic's sandbox can be identified as vendor-specific.
5. [ ] Identify the **customer organization** sponsoring production access. Production needs approval from both that organization and Epic.
6. [ ] Work with the customer's analysts on activation, user security and where in the workflow the app appears.

## Typical blockers

- Production access stalls without a committed customer sponsor. Secure one during discovery.
- Scope changes after registration can trigger another review. Freeze the API list before submitting.
- Sandbox behavior isn't proof of production behavior. Each customer's upgrade level differs; see [0002](../decisions/0002-fhir-r4-us-core-baseline.md).

## What the architect owns

The API and scope list, the client-authentication design, the redirect-URI inventory, the sandbox test evidence, and the go-live checklist with the customer's team.
