# Phased delivery

Six phases, with the three EHR registration tracks running **in parallel** with the build, because registration, not code, usually sets the critical path. Durations are relative and illustrative; calibrate them in discovery.

```mermaid
gantt
    title Lab results SMART app: illustrative delivery (weeks)
    dateFormat YYYY-MM-DD
    axisFormat Wk %W
    tickInterval 2week
    todayMarker off

    section Foundation
    Discovery                       :d1, 2001-01-01, 3w
    Sandbox build (core + adapters) :b1, after d1, 6w

    section Registration tracks
    Epic registration & sponsor     :r1, 2001-01-08, 9w
    athenahealth onboarding         :r2, 2001-01-08, 5w
    eCW registration & publish      :r3, 2001-01-08, 6w

    section Production
    Pilot (first site per EHR)      :p1, after b1 r1 r2 r3, 4w
    Go-live & hypercare             :g1, after p1, 3w
    Support & scale-out             :s1, after g1, 4w
```

## Phases

| Phase | Entry criteria | Exit criteria | Architect deliverables |
|---|---|---|---|
| **1. Discovery** | Sponsor and target EHRs named | Scope, audiences and API list agreed; certified vs contract decision made per vendor; pilot sites identified | Context diagram, initial decision records, risk register, registration plan |
| **2. Sandbox build** | API list frozen | Core app + adapters pass sandbox and [Inferno](https://inferno.healthit.gov/) tests for every target EHR | Adapter specs, test evidence, security design ([0003](../decisions/0003-public-vs-confidential-client-pkce.md), [0006](../decisions/0006-token-and-session-storage.md)) |
| **3. Registration** (parallel) | Starts during discovery, once target EHRs and audiences are known | Production clients registered; site enablement path confirmed per vendor | Registration packets per [playbook](../playbook/) |
| **4. Pilot** | Sandbox exit + site enabled | Clinical sign-off at one site per EHR | [Go-live checklist](../playbook/go-live-readiness.md) completed for pilot sites |
| **5. Go-live** | Pilot sign-off | Hypercare exit criteria met | Runbooks, monitoring, rollback plan |
| **6. Support & scale-out** | Hypercare exit | New sites onboard by configuration only | Site onboarding template, adapter change log |

## Why it's shaped this way

- **Start registration during discovery, not after the build.** Each vendor's route to production ([comparison matrix](../playbook/ehr-comparison-matrix.md)) involves people outside the team: customer sponsors, practice admins, contracting.
- **One pilot site per EHR** before any scale-out. Site differences show up in production, not in the sandbox.
- **Scale-out should be configuration, not code.** If onboarding a new site needs a code change, the [adapter layer](../architecture/per-ehr-adapter-layer.md) is missing something.
