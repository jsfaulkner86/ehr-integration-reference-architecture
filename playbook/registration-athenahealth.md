# Registration checklist: athenahealth

*Sources: [Certified APIs](https://docs.athenahealth.com/api/guides/certified-apis), [Testing in Sandbox](https://docs.athenahealth.com/api/guides/testing-sandbox), [developer documentation](https://docs.athenahealth.com/api/). Check them for current steps.*

## Prerequisites

- [ ] Decide whether the app uses **only Certified APIs**. That keeps onboarding self-service with no contract. Any athenaOne or non-certified FHIR API needs a contract.
- [ ] Decide the app type: a patient health record (PHR) app, or a provider-facing / system app. The two have different enablement models.
- [ ] Naming, company website and app description ready. athenahealth publishes naming requirements.
- [ ] Launch URL ready for provider apps. With one, a production provider app is set up as an embedded app in athenaOne.

## Steps

1. [ ] Create a developer account and create the app in the developer console. Store the credentials in a secret manager, never in code.
2. [ ] Test in the **Preview** sandbox (practice ID `195900`) with the published test patients.
3. [ ] Confirm that every endpoint you call is a Certified API, if you're staying contract-free.
4. [ ] **PHR app:** once created, it's enabled for all athenahealth customers. Data flows only after each patient consents.
5. [ ] **Provider app:** find a practice willing to enable it on its admin page. You can't test against real practice data until one does.
6. [ ] Confirm the practice can see the connection and API traffic in its admin tools, and knows it can disable the app.

## Typical blockers

- Provider apps can't move forward without a practice partner. Line one up during discovery.
- A late decision to call a non-certified API brings in contracting. Decide scope before you build.
- Each practice can disable the app at any time. Monitor for lost access and alert on it.

## What the architect owns

The certified vs non-certified decision ([0001](../decisions/0001-smart-on-fhir-over-proprietary-apis.md)), the app-type decision, the sandbox test evidence, and the practice partner plan.
