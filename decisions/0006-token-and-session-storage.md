# 0006. Tokens stay server-side; the browser holds only a session cookie

**Status:** Accepted · **Date:** 2026-12 · **Deciders:** Integration architect

## Context

An access token from an EHR is a key to patient data. Where it's stored, for how long, and what's logged alongside it are the questions a security reviewer will spend the most time on. Browser storage (`localStorage`, `sessionStorage`) can be read by any script running on the page, so a single cross-site scripting flaw becomes a data breach.

This follows from [0003](0003-public-vs-confidential-client-pkce.md): the app is a confidential client behind a backend-for-frontend.

## Decision

- Access and refresh tokens are stored **only on the server**, encrypted at rest and keyed to a server-side session.
- The browser receives a short-lived session cookie that is `HttpOnly` and `Secure`. For standalone launch it's `SameSite=Lax`. When the EHR embeds the app in a cross-site iframe, browsers withhold `Lax`/`Strict` cookies, so embedded sessions use `SameSite=None; Secure` (with `Partitioned` where third-party cookies are restricted). Those sessions rely on the OAuth `state` check plus an anti-CSRF token for any state-changing request.
- Each session is bound to one launch: one FHIR server, one patient context. A new launch creates a new session, so context can't leak between charts.
- Refresh tokens are rotated whenever the server supports it. A failed refresh ends the session and asks the user to re-launch.

## Options considered

| Option | Pros | Cons |
|---|---|---|
| **Server-side tokens + HttpOnly cookie (chosen)** | Tokens are out of reach of page scripts; central revocation; clean audit | Needs a session store |
| Tokens in browser memory only | No server storage | Lost on refresh; still exposed to scripts on the page |
| Tokens in `localStorage` | Easy; survives reloads | Readable by any script on the page; fails most security reviews |

## Consequences

- **Easier:** answering "where is PHI access controlled?" There's one place, and it's logged.
- **Harder:** the session store is now sensitive infrastructure (encryption keys, expiry, scaling).
- **To watch:** browser third-party-cookie policies keep changing. Test the embedded configuration in each vendor's EHR during sandbox testing, and note the results in the [playbook](../playbook/).

## Implementation notes

- Never log tokens, authorization codes or FHIR response bodies. Log request IDs, resource types and outcome codes.
- Never put PHI or tokens in URLs. They end up in browser history, proxies and analytics.
- Session lifetime follows the shorter of the token's `expires_in` and the organization's idle-timeout policy.

## References

- [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- [RFC 9700: OAuth 2.0 Security Best Current Practice](https://www.rfc-editor.org/rfc/rfc9700)
- [HHS: HIPAA Security Rule](https://www.hhs.gov/hipaa/for-professionals/security/index.html)
