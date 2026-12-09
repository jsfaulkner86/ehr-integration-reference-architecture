# Phased delivery

Six phases, seven decision gates, and three EHR registration tracks running **in parallel** with the build, because registration, not code, usually sets the critical path. Durations are relative and illustrative; calibrate them in discovery.

```mermaid
gantt
    title Lab results SMART app: illustrative delivery with gates (weeks)
    dateFormat YYYY-MM-DD
    axisFormat Wk %W
    tickInterval 2week
    todayMarker off

    section Foundation
    Discovery                         :d1, 2001-01-01, 3w
    G1 Discovery sign-off             :milestone, g1, after d1, 0d
    Sandbox build (core + adapters)   :b1, after d1, 6w
    G2 Security and adapter design    :milestone, g2, 2001-02-05, 0d
    G3 Sandbox exit                   :milestone, g3, after b1, 0d

    section Registration tracks
    G0 API route and scopes agreed    :milestone, g0, 2001-01-08, 0d
    Epic registration and sponsor     :crit, r1, 2001-01-08, 9w
    Epic production access            :milestone, m1, after r1, 0d
    athenahealth onboarding           :r2, 2001-01-08, 5w
    athenahealth production access    :milestone, m2, after r2, 0d
    eCW registration and publish      :r3, 2001-01-08, 6w
    eCW production access             :milestone, m3, after r3, 0d

    section Production
    G4 Pilot go or no-go              :milestone, g4, after b1 r1 r2 r3, 0d
    Pilot (first site per EHR)        :crit, p1, after b1 r1 r2 r3, 4w
    G5 Go-live go or no-go            :milestone, g5, after p1, 0d
    Go-live and hypercare             :crit, g6, after p1, 3w
    G6 Hypercare exit                 :milestone, g7, after g6, 0d
    Support and scale-out             :s1, after g6, 4w
```

Diamonds are gates and milestones; red bars are the **critical path**. In this illustration the longest registration track, not the build, decides when the pilot can start: the build finishes about a week before the last production access arrives. That slack is where vendor review findings get fixed without moving the pilot date.

## Phases

| Phase | Entry criteria | Exit criteria | Architect deliverables |
|---|---|---|---|
| **1. Discovery** | Sponsor and target EHRs named | Scope, audiences and API list agreed; certified vs contract decision made per vendor; pilot sites identified | Context diagram, initial decision records, risk register, registration plan |
| **2. Sandbox build** | API list frozen | Core app + adapters pass sandbox and [Inferno](https://inferno.healthit.gov/) tests for every target EHR | Adapter specs, test evidence, security design ([0003](../decisions/0003-public-vs-confidential-client-pkce.md), [0006](../decisions/0006-token-and-session-storage.md)) |
| **3. Registration** (parallel) | Starts during discovery, once target EHRs and audiences are known | Production clients registered; site enablement path confirmed per vendor | Registration packets per [playbook](../playbook/) |
| **4. Pilot** | Sandbox exit + site enabled | Clinical sign-off at one site per EHR | [Go-live checklist](../playbook/go-live-readiness.md) completed for pilot sites |
| **5. Go-live** | Pilot sign-off | Hypercare exit criteria met | Runbooks, monitoring, rollback plan |
| **6. Support & scale-out** | Hypercare exit | New sites onboard by configuration only | Site onboarding template, adapter change log |

## Decision gates

Each gate is a decision with named evidence, not a date. If the evidence isn't there, the gate doesn't pass and the plan moves, visibly, instead of the risk moving silently into production.

| Gate | When | Decision | Decided by | Evidence required | Decision records settled |
|---|---|---|---|---|---|
| **G0** API route and scopes agreed | Week 2 of discovery | Which EHRs, which audiences (clinician, patient), certified API or contract route per vendor, and the scope list | Integration architect, with the sponsor | Vendor route per the [comparison matrix](../playbook/ehr-comparison-matrix.md); draft scope list | [0001](../decisions/0001-smart-on-fhir-over-proprietary-apis.md), [0002](../decisions/0002-fhir-r4-us-core-baseline.md), [0004](../decisions/0004-minimum-necessary-scopes.md) |
| **G1** Discovery sign-off | End of discovery | Scope, pilot sites, and who owns the v2-to-FHIR mapping | Sponsor, on the architect's recommendation | Context diagram, risk register, registration plan, pilot sites named | [0005](../decisions/0005-where-v2-to-fhir-mapping-lives.md) |
| **G2** Security and adapter design | Two weeks into the build | Client type, token handling and adapter boundaries are fixed before adapters multiply | Integration architect; security review consulted | Threat model, [security design](../security-compliance.md), adapter interface | [0003](../decisions/0003-public-vs-confidential-client-pkce.md), [0006](../decisions/0006-token-and-session-storage.md), [0007](../decisions/0007-per-ehr-adapter-layer.md) |
| **G3** Sandbox exit | End of the build | The app is ready for production review | Integration architect; QA responsible | [Inferno](https://inferno.healthit.gov/) results and vendor sandbox runs for every target EHR ([testing strategy](../testing-strategy.md)) | — |
| **G4** Pilot go/no-go | All production access granted | Start the pilot at one site per EHR | Sponsor, with site IT and the clinical lead | Production credentials per vendor, site enablement confirmed, [go-live checklist](../playbook/go-live-readiness.md) started | — |
| **G5** Go-live go/no-go | End of pilot | Release beyond the pilot sites | Sponsor (see [team roles](team-roles.md)) | Clinical sign-off per EHR, open defects triaged, rollback plan tested | — |
| **G6** Hypercare exit | End of hypercare | Hand over to steady-state support | Integration architect, with support lead | Incident trend down, runbooks used at least once, monitoring alerts tuned | — |

The vendor **production access** milestones sit on the registration tracks: each vendor's track ends when its production credentials and site enablement path are in hand.

## Why it's shaped this way

- **Start registration during discovery, not after the build.** Each vendor's route to production ([comparison matrix](../playbook/ehr-comparison-matrix.md)) involves people outside the team: customer sponsors, practice admins, contracting.
- **One pilot site per EHR** before any scale-out. Site differences show up in production, not in the sandbox.
- **Scale-out should be configuration, not code.** If onboarding a new site needs a code change, the [adapter layer](../architecture/per-ehr-adapter-layer.md) is missing something.
