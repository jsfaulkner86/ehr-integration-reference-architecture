# Architecture decision records

Each record captures one significant decision: the context, the options that were weighed, what was chosen and what it costs. They're short by design: one page, readable in a few minutes.

| # | Decision | Status | Settled at gate |
|---|---|---|---|
| [0001](0001-smart-on-fhir-over-proprietary-apis.md) | SMART on FHIR as the integration surface, not proprietary vendor APIs | Accepted | G0 |
| [0002](0002-fhir-r4-us-core-baseline.md) | FHIR R4 with US Core as the baseline, discovered at runtime | Accepted | G0 |
| [0003](0003-public-vs-confidential-client-pkce.md) | Confidential client behind a backend-for-frontend; PKCE everywhere | Accepted | G2 |
| [0004](0004-minimum-necessary-scopes.md) | Request the minimum necessary scopes, as narrowly as each server allows | Accepted | G0 |
| [0005](0005-where-v2-to-fhir-mapping-lives.md) | HL7 v2-to-FHIR mapping lives upstream, never in the app | Accepted | G1 |
| [0006](0006-token-and-session-storage.md) | Tokens stay server-side; the browser holds only a session cookie | Accepted | G2 |
| [0007](0007-per-ehr-adapter-layer.md) | A per-EHR adapter layer, not a lowest-common-denominator app | Accepted | G2 |

Gates are defined in the [delivery plan](../delivery/phased-delivery.md#decision-gates): each record must be accepted by its gate.

New records start from the [template](0000-template.md).

**Status legend:** *Proposed* (under discussion) · *Accepted* (in force) · *Superseded* (replaced by a later record, which is linked).
