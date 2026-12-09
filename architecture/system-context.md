# System context

```mermaid
flowchart LR
    subgraph Lab["Laboratory"]
        LIS["Lab information system"]
    end

    subgraph Org["Health system / practice"]
        IE["Interface engine"]
        EHR["EHR<br/>(Epic, athenahealth or eCW)"]
        AUTH["EHR authorization server<br/>(OAuth 2.0)"]
        FHIR["EHR FHIR R4 API<br/>(US Core)"]
        EHR --- AUTH
        EHR --- FHIR
    end

    subgraph Product["Our product"]
        APP["SMART on FHIR app<br/>(lab results viewer)"]
        ADP["Per-EHR adapter<br/>configuration"]
        APP --- ADP
    end

    CL(["Clinician"])
    PT(["Patient"])
    HISP["Direct / HISP<br/>(fallback push)"]

    LIS -- "HL7 v2 ORU^R01" --> IE
    IE -- "results interface" --> EHR
    CL -- "opens app inside EHR" --> EHR
    EHR -- "SMART EHR launch" --> APP
    PT -- "standalone launch" --> APP
    APP -- "authorize / token" --> AUTH
    APP -- "read DiagnosticReport, Observation" --> FHIR
    IE -. "Direct secure message" .-> HISP
```

## What this shows

The app never receives lab data straight from the lab. Results flow the way they already do in every health system: the lab information system sends HL7 v2 `ORU^R01` messages through an interface engine into the EHR, which stays the **system of record**. The app reads the filed results back out through the EHR's certified FHIR API.

That one choice settles a lot. Result corrections, patient matching, clinician routing and legal retention all stay where the health system already governs them. The app's job is presentation and workflow, not record-keeping.

## Who owns what

| Component | Owner | Architect's concern |
|---|---|---|
| Lab information system | Lab / reference lab | Message conformance, LOINC coding |
| Interface engine | Health system integration team | v2 mapping, routing, error queues |
| EHR, authorization server, FHIR API | EHR vendor + health system IT | Registration, scopes, version and capability differences |
| SMART app + adapters | Our team | Launch, token handling, display safety |
| Direct / HISP | Health system's accredited HISP | Fallback delivery outside the EHR |

## Design decisions

[0001 SMART on FHIR](../decisions/0001-smart-on-fhir-over-proprietary-apis.md) · [0002 FHIR R4 + US Core](../decisions/0002-fhir-r4-us-core-baseline.md)
