# Per-EHR adapter layer

```mermaid
flowchart TB
    CORE["Core app<br/>(vendor-neutral: launch, display, safety rules)"]
    PORT["Adapter interface<br/>discover() · scopesFor(context) · normalize(bundle) · knownGaps()"]
    CORE --> PORT

    subgraph Adapters
        EPIC["Epic adapter"]
        ATHENA["athenahealth adapter"]
        ECW["eClinicalWorks adapter"]
    end

    PORT --> EPIC
    PORT --> ATHENA
    PORT --> ECW

    CFG[("Per-site configuration<br/>client IDs, endpoints, scopes,<br/>feature flags")]
    EPIC --- CFG
    ATHENA --- CFG
    ECW --- CFG

    DISC["Runtime discovery<br/>.well-known/smart-configuration<br/>CapabilityStatement"]
    PORT --> DISC
```

## Why an adapter layer

The certified APIs give the three vendors a shared *shape*, but every deployment still differs in ways that matter: how apps are registered, which scopes are granted by default, which optional US Core elements are filled in, how search paging behaves, and how each site's upgrade level changes all of the above.

Putting those differences in one place keeps the core app vendor-neutral and makes the differences **visible and testable**, instead of leaving them as `if (vendor === …)` checks scattered through the code.

## What lives where

| Concern | Core app | Adapter | Per-site config |
|---|---|---|---|
| Launch flow, PKCE, `state` | ✓ | | |
| Display rules, correction badges | ✓ | | |
| Which scopes to request | | ✓ | overrides |
| Mapping vendor quirks to the US Core shape | | ✓ | |
| Known gaps (e.g. no refresh token for a client type) | | ✓ | |
| Client IDs, endpoints, enabled features | | | ✓ |

## Rules for the team

1. **No vendor names in the core app.** If the core needs to know, the adapter interface is missing a method.
2. **Discovery beats configuration.** Configuration overrides what runtime discovery finds, never the other way around.
3. **Every quirk an adapter handles gets a test** built from a sandbox response, plus a line in the [playbook](../playbook/).

## Design decisions

[0001 SMART on FHIR](../decisions/0001-smart-on-fhir-over-proprietary-apis.md) · [0002 FHIR R4 + US Core](../decisions/0002-fhir-r4-us-core-baseline.md)
