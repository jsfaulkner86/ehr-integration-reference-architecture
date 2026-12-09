# SMART standalone launch

The user opens the app directly, for example a patient from a portal link or a phone. There's no EHR session, so the app has to establish which FHIR server and which patient it's working with.

```mermaid
sequenceDiagram
    autonumber
    actor U as Patient or clinician
    participant App as SMART app
    participant AS as EHR authorization server
    participant API as EHR FHIR API

    U->>App: Opens app, chooses their health system
    Note over App: Look up fhir-base for that organization<br/>(configured endpoint directory)
    App->>API: GET {fhir-base}/.well-known/smart-configuration
    API-->>App: authorize + token endpoints, capabilities
    Note over App: Create state + PKCE verifier (S256)
    App->>AS: Redirect to /authorize (scope incl. launch/patient, state, code_challenge, aud)
    AS->>U: Sign in to patient portal / EHR account
    AS->>U: Select patient (if proxy access) and approve scopes
    AS-->>App: Redirect with code + state
    App->>AS: POST /token (code, code_verifier)
    AS-->>App: access_token, patient, granted scope, refresh_token (if granted)
    App->>API: GET Observation?patient={id}&category=laboratory
    API-->>App: Lab results (US Core)
```

## How it differs from the EHR launch

| | EHR launch | Standalone launch |
|---|---|---|
| Who starts it | The EHR, from an open chart | The user, from outside the EHR |
| How the server is known | `iss` on the launch URL | The app's own endpoint directory |
| How the patient is chosen | Already in context (`launch` scope) | Selected during authorization (`launch/patient` scope) |
| Typical scopes | `user/…` or `patient/…` | `patient/…` |
| Consent | Usually covered by the organization | The patient approves scopes themselves |

## What matters here

- **Endpoint discovery is a product problem.** Patients don't know FHIR base URLs. Each vendor publishes an endpoint list for its customer organizations, and the app needs a maintained directory built from those lists.
- **The patient may grant less than you asked for.** Read the `scope` value in the token response and adapt. Hide what wasn't granted instead of failing.
- **Proxy access** (parents, caregivers) means the signed-in user and the patient can be different people. Always display whose results are on screen.

## Design decisions

[0001 SMART on FHIR](../decisions/0001-smart-on-fhir-over-proprietary-apis.md) · [0002 FHIR R4 + US Core](../decisions/0002-fhir-r4-us-core-baseline.md)

Reference: [SMART App Launch: standalone launch](https://hl7.org/fhir/smart-app-launch/app-launch.html)
