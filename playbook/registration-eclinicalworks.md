# Registration checklist: eClinicalWorks

*Sources: [eClinicalWorks Developer Portal](https://fhir.eclinicalworks.com/ecwopendev/), [Getting Started](https://fhir.eclinicalworks.com/ecwopendev/getting-started). Check them for current steps.*

## Prerequisites

- [ ] Decide the audience. Provider apps register on the eClinicalWorks Developer Portal. **Patient-facing apps go through healow**, which has its own developer sign-up.
- [ ] Identify whether any scope you need is **contract-required**. Those need a scope review and a pricing agreement before you can publish.
- [ ] Choose the authentication method. eCW recommends asymmetric private-key JWT and also supports client secret ([0003](../decisions/0003-public-vs-confidential-client-pkce.md)).
- [ ] Redirect URIs and the launch URL ready per environment.

## Steps

1. [ ] Sign up on the Developer Portal. This also creates an account on eCW's vendor support portal.
2. [ ] Register the app with only the scopes it needs ([0004](../decisions/0004-minimum-necessary-scopes.md)).
3. [ ] Test against the eCW sandbox, covering both EMR launch and standalone launch if you use both.
4. [ ] Publish to production once testing is complete.
5. [ ] Share the **activation code** with each client practice. They activate the app without eCW involvement.

## Typical blockers

- A contract-required scope discovered late adds a commercial step. Review scopes in discovery.
- Mixing patient-facing and provider-facing features in one app crosses two programs (Developer Portal and healow). Plan them as separate registrations.
- Activation codes are managed per client. Track them in deployment runbooks, not inboxes.

## What the architect owns

The scope inventory and contract check, the auth design, the sandbox test evidence, and the client activation runbook.
