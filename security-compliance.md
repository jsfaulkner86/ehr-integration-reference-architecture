# Security and compliance

The app reads protected health information (PHI) on behalf of clinicians and patients. These are the controls it's designed around and the threats they answer. This page isn't legal advice: each deployment's privacy and security officers decide what applies.

## Principles

- **Minimum necessary.** Request only the scopes and data that lab-results display needs ([0004](decisions/0004-minimum-necessary-scopes.md)), in line with the HIPAA [minimum necessary standard](https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/minimum-necessary-requirement/index.html).
- **The EHR stays the system of record.** The app stores no clinical data beyond what a session needs ([system context](architecture/system-context.md)).
- **Tokens never reach the browser.** Confidential client behind a backend-for-frontend ([0003](decisions/0003-public-vs-confidential-client-pkce.md), [0006](decisions/0006-token-and-session-storage.md)).

## PHI handling rules

| Rule | Why |
|---|---|
| No PHI or tokens in URLs | URLs end up in browser history, proxy logs and analytics |
| No PHI, tokens or FHIR response bodies in application logs | Logs are widely accessible and long-lived; log request IDs, resource types and outcome codes instead |
| No third-party analytics or session-replay scripts on PHI screens | They can capture what's on screen |
| No caching of results beyond the session | A later correction must never be hidden by a stale copy |
| Encryption in transit (TLS 1.2+) and at rest for the session store | Baseline [HIPAA Security Rule](https://www.hhs.gov/hipaa/for-professionals/security/index.html) safeguard |

## Audit logging

Every session records, without PHI content: who launched (`fhirUser`), from which site and EHR, the patient context *identifier*, scopes granted, resource types read, timestamps and outcome. Logs are retained according to the customer's policy and are available to the site for its own audits.

## Threat model

| Threat | Control |
|---|---|
| Token theft from the browser (XSS) | Tokens held server-side; `HttpOnly` session cookie; Content Security Policy |
| Authorization code interception | PKCE `S256` on every flow ([RFC 7636](https://www.rfc-editor.org/rfc/rfc7636)) |
| Cross-site request forgery on the redirect | `state` generated per request and verified on return |
| Malicious FHIR server via forged `iss` | `iss` checked against a per-deployment allow-list before discovery ([EHR launch](architecture/smart-ehr-launch.md)) |
| Open redirect | Exact registered redirect URIs; no wildcards |
| Scope creep over time | Scope list in version control with a justification per scope; reviewed at each release |
| Wrong-patient display | One session per launch; patient context only from the token response; patient name always visible |
| Stolen client credentials | Asymmetric client auth with key rotation; private keys only in a secret manager |
| Lost site access going unnoticed | Per-site monitoring of authorization failures ([risk R10](delivery/risk-register.md)) |

## References

- [SMART App Launch](https://hl7.org/fhir/smart-app-launch/)
- [RFC 9700: OAuth 2.0 Security Best Current Practice](https://www.rfc-editor.org/rfc/rfc9700)
- [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- [ONC information blocking](https://www.healthit.gov/topic/information-blocking)
