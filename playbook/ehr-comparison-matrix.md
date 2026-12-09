# EHR comparison matrix: Epic, athenahealth, eClinicalWorks

*As of December 2026, from each vendor's public developer documentation. Vendor programs change often, so re-check the linked source before you plan around any cell. "Confirm with vendor" means the public pages reviewed didn't state it.*

| | Epic | athenahealth | eClinicalWorks |
|---|---|---|---|
| **Developer program** | Epic on FHIR developer site with self-service client registration [E1] | Developer portal and console; apps created self-service [A1] | eClinicalWorks Developer Portal; self-service sign-up and app registration [C1] |
| **Path to production** | Access to Epic systems needs approval from both an Epic customer organization and Epic [E2] | Apps using only Certified APIs: self-service onboarding; each practice enables the app itself. Non-certified APIs need a contract [A1] | Apps without contract-required scopes: publish, then share an activation code with clients. Contract-required scopes: scope review + pricing agreement [C1] |
| **Who enables it at a site** | The customer organization, with Epic [E2] | The practice, through an admin page; it can also disable the app at any time [A1] | The client, using your activation code; "without eCW intervention" [C2] |
| **Patient-facing (PHR) apps** | Standalone launch through the patient portal; confirm distribution terms with vendor | Certified-API-only PHR apps are enabled across all customers automatically; data flows once the patient consents [A1] | Patient-facing APIs are served through healow (separate developer sign-up) [C1] |
| **Public sandbox** | Yes, with sample/synthetic data and test patients and portal users [E1][E3] | Yes: "Preview" environment, practice ID `195900`, granted automatically to new apps [A2] | Yes, sandbox testing is part of registration [C2] |
| **Published test patients** | Yes [E3] | Yes, 7 test patients listed with FHIR IDs [A2] | Confirm with vendor |
| **EHR (embedded) launch** | Supported [E2] | Provider apps with a launch URL are configured as embedded apps in athenaOne [A1] | Supported ("EMR Launch") [C2] |
| **Standalone launch** | Supported (patient portal) [E2] | Supported for PHR apps (3-legged OAuth) [A1] | Supported [C2] |
| **Client authentication** | JWT assertion signed with a registered key pair (documented, preferred) [E2]; confirm other methods with vendor | Client ID + secret for sandbox calls [A2]; confirm asymmetric support with vendor | Asymmetric private-key JWT (recommended) or client secret [C2] |
| **Refresh tokens** | Docs tie refresh tokens to JWT client authentication and a refresh-token app setting [E2]; confirm current rules | Confirm with vendor | Confirm with vendor |
| **FHIR / data baseline** | FHIR R4 (older DSTU2/STU3 also listed); USCDI [E1] | FHIR R4 Certified APIs for USCDI data elements [A1] | FHIR R4, USCDI v3 [C1] |
| **Lab results read** | `Observation` (Labs) and `DiagnosticReport` (Results): R4 read + search [E1] | Via Certified FHIR R4 (USCDI) APIs [A1] | Via FHIR R4 APIs; confirm resource list in API specifications [C1] |
| **Other capabilities worth knowing** | Multiple FHIR versions side by side | CDS Hooks, event notifications, changed-data subscriptions [A3] | Backend services (bulk) with asymmetric auth [C2] |

## Sources

- **[E1]** Epic on FHIR: https://fhir.epic.com/
- **[E2]** Epic on FHIR, OAuth 2.0 documentation: https://fhir.epic.com/Documentation?docId=oauth2
- **[E3]** Epic on FHIR, sandbox test data: https://fhir.epic.com/Documentation?docId=testpatients
- **[A1]** athenahealth, Certified APIs: https://docs.athenahealth.com/api/guides/certified-apis
- **[A2]** athenahealth, Testing in Sandbox: https://docs.athenahealth.com/api/guides/testing-sandbox
- **[A3]** athenahealth developer documentation: https://docs.athenahealth.com/api/
- **[C1]** eClinicalWorks Developer Portal: https://fhir.eclinicalworks.com/ecwopendev/
- **[C2]** eClinicalWorks, Getting Started: https://fhir.eclinicalworks.com/ecwopendev/getting-started

## What this means for the architecture

- **Three different routes to production.** Epic needs approval from a customer organization and Epic. athena lets each practice switch certified-API apps on or off. eCW uses activation codes. The [delivery plan](../delivery/phased-delivery.md) treats each route as its own track with its own lead time.
- **Client authentication isn't uniform.** That's why [0003](../decisions/0003-public-vs-confidential-client-pkce.md) prefers asymmetric keys but keeps a secret-based fallback in the adapter.
- **Patient-facing and provider-facing apps take different paths** at athena and eCW (eCW sends patient apps through healow). Decide early which audience ships first.
- **"Certified-only" is a strategic choice.** At athena and eCW, staying within certified APIs avoids a contract. Each step outside them needs a commercial conversation, so record it in a decision record ([0001](../decisions/0001-smart-on-fhir-over-proprietary-apis.md)).
