# Go-live readiness checklist

Use this per site, not per vendor: two sites on the same EHR can differ. A site goes live when every **must** item is checked and signed off by its named owner.

## Technical (owner: integration architect)

- [ ] **Must:** production client registered and enabled at this site; redirect URIs verified.
- [ ] **Must:** `.well-known/smart-configuration` and CapabilityStatement captured from production and checked against the adapter's expectations ([0002](../decisions/0002-fhir-r4-us-core-baseline.md)).
- [ ] **Must:** launch tested end to end in production with a test patient the site provides: EHR launch, standalone launch, token refresh, expiry.
- [ ] **Must:** lab results tested for `final`, `preliminary`, `corrected` and `cancelled` statuses, with display matching the source ([lab results data flow](../architecture/lab-results-data-flow.md)).
- [ ] Performance checked at expected concurrency; paging behaves on patients with long histories.

## Security and privacy (owner: security lead)

- [ ] **Must:** scopes match the approved list ([0004](../decisions/0004-minimum-necessary-scopes.md)).
- [ ] **Must:** tokens server-side only; no PHI or tokens in logs or URLs ([0006](../decisions/0006-token-and-session-storage.md)).
- [ ] **Must:** keys rotated from any used in test; JWKS endpoint monitored.
- [ ] Audit logging confirmed and retained according to policy.

## Clinical (owner: clinical lead at the site)

- [ ] **Must:** a clinician has reviewed displayed results against the EHR's own result view for the agreed test cases.
- [ ] **Must:** the correction / amendment display has been reviewed and approved.
- [ ] Training and tip sheet delivered to the pilot users.

## Support and rollback (owner: delivery lead)

- [ ] **Must:** support path agreed: who the site calls, our response times, vendor escalation.
- [ ] **Must:** rollback plan: how the site disables the app (admin page, activation, or vendor request) and who decides.
- [ ] Monitoring and alerts on launch failures, token errors and lost site access.
- [ ] Hypercare window and exit criteria agreed.
