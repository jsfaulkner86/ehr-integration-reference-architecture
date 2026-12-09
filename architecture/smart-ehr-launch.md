# SMART EHR launch

The clinician is already in a patient's chart and opens the app from inside the EHR. The app starts with the patient (and often the encounter) already selected.

```mermaid
sequenceDiagram
    autonumber
    actor C as Clinician
    participant EHR as EHR
    participant App as SMART app
    participant AS as EHR authorization server
    participant API as EHR FHIR API

    C->>EHR: Opens app from patient chart
    EHR->>App: GET /launch?iss={fhir-base}&launch={opaque}
    App->>API: GET {iss}/.well-known/smart-configuration
    API-->>App: authorize + token endpoints, scopes, PKCE methods
    Note over App: Check iss against allow-list<br/>Create state + PKCE verifier (S256)
    App->>AS: Redirect to /authorize (launch, scope, state, code_challenge, aud={iss})
    AS->>C: Sign-in / consent if needed
    AS-->>App: Redirect with code + state
    Note over App: Verify state matches
    App->>AS: POST /token (code, code_verifier)
    AS-->>App: access_token, patient, encounter, scope, expires_in, refresh_token (if granted)
    App->>API: GET DiagnosticReport?patient={id}&category=LAB
    App->>API: GET Observation?patient={id}&category=laboratory
    API-->>App: Lab results (US Core)
    Note over App,AS: Before expiry: POST /token grant_type=refresh_token
```

## What matters here

- **Validate `iss` before anything else.** The launch URL tells the app which FHIR server to trust. An app that follows any `iss` it receives can be pointed at a malicious server. Keep an allow-list per deployment.
- **`launch` is opaque and single-use.** The app passes it to the authorization server unchanged. It's how the EHR binds this authorization to the chart the clinician has open.
- **PKCE (`S256`) and `state` every time,** including for confidential clients. SMART App Launch 2.0 requires PKCE, and `state` is the defense against cross-site request forgery on the redirect.
- **Patient context comes from the token response,** never from the URL. The `patient` value returned alongside the access token is the only one to trust.
- **Plan for expiry mid-session.** Clinicians leave apps open. Refresh silently when a refresh token was granted, and fail closed (re-launch) when it wasn't.

## Design decisions

[0001 SMART on FHIR](../decisions/0001-smart-on-fhir-over-proprietary-apis.md) · [0002 FHIR R4 + US Core](../decisions/0002-fhir-r4-us-core-baseline.md)

Reference: [SMART App Launch: EHR launch](https://hl7.org/fhir/smart-app-launch/app-launch.html)
