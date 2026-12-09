# 0003. Confidential client behind a backend-for-frontend; PKCE everywhere

**Status:** Accepted · **Date:** 2026-12 · **Deciders:** Integration architect

## Context

SMART distinguishes **public clients**, which can't keep a secret (code running entirely in a browser or on a phone), from **confidential clients**, which can (code running on a server). The choice affects which authentication methods the EHR will allow, whether refresh tokens are issued, how long sessions can last, and how a security reviewer will judge the app.

SMART App Launch 2.0 requires PKCE for all clients. It also defines asymmetric client authentication (`private_key_jwt`) as the preferred method for confidential clients. IETF guidance for browser-based apps ([OAuth 2.0 for Browser-Based Applications](https://datatracker.ietf.org/doc/draft-ietf-oauth-browser-based-apps/)) recommends a backend-for-frontend and advises against keeping tokens in browser-accessible storage. General OAuth hardening follows [RFC 9700](https://www.rfc-editor.org/rfc/rfc9700).

## Decision

Run the app as a **confidential client behind a backend-for-frontend (BFF)**: a thin server that performs the OAuth exchange, holds the tokens and proxies FHIR calls. The browser only ever holds a session cookie. Use **asymmetric client authentication** wherever the vendor supports it, falling back to a client secret where it doesn't. **PKCE (`S256`) is used on every flow,** confidential or not.

## Options considered

| Option | Pros | Cons |
|---|---|---|
| **Confidential client + BFF (chosen)** | Tokens never reach the browser; refresh tokens more likely to be granted; strongest security-review story | A server component to run and secure |
| Public client, browser-only (SPA) | No server; simplest to deploy | Tokens exposed to any script on the page; refresh often limited or unavailable; harder security review |
| Public client, native mobile app | Good patient experience | Same secret-keeping limits; app store release cycle for every fix |

## Consequences

- **Easier:** security questionnaires and vendor app reviews. Longer clinician sessions without forcing a re-launch.
- **Harder:** the BFF is now production infrastructure. It needs hosting, monitoring, key rotation and its own threat model.
- **To watch:** each vendor's support for asymmetric authentication and refresh tokens by client type. Record it in the [comparison matrix](../playbook/ehr-comparison-matrix.md).

## Implementation notes

- Publish the app's public keys at a JWKS URL and rotate keys on a schedule. Never put private keys in the repo or the container image.
- Public demos (like the companion launch demo) may run as public clients against open sandboxes. Label them clearly; the production pattern is this decision.
- Register the exact redirect URIs per environment. Wildcards are a common vendor-review rejection.

## References

- [SMART App Launch: client authentication](https://hl7.org/fhir/smart-app-launch/client-confidential-asymmetric.html)
- [RFC 7636: PKCE](https://www.rfc-editor.org/rfc/rfc7636)
- [RFC 9700: OAuth 2.0 Security Best Current Practice](https://www.rfc-editor.org/rfc/rfc9700)
- [OAuth 2.0 for Browser-Based Applications (IETF draft)](https://datatracker.ietf.org/doc/draft-ietf-oauth-browser-based-apps/)
