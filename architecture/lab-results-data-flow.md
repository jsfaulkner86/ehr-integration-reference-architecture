# Lab results data flow

```mermaid
flowchart TD
    subgraph V2["HL7 v2 ORU^R01 (from the lab)"]
        MSH["MSH: message header"]
        PID["PID: patient identity"]
        ORC["ORC: order control"]
        OBR["OBR: order / report<br/>OBR-25 result status"]
        OBX["OBX (1..n): each result<br/>value, units, range, flag, LOINC"]
        SPM["SPM: specimen"]
    end

    IE{{"Interface engine<br/>maps per HL7 v2-to-FHIR"}}

    subgraph F["FHIR R4 / US Core (in the EHR)"]
        PAT["Patient"]
        DR["DiagnosticReport<br/>category = LAB<br/>status"]
        OBS["Observation (1..n)<br/>category = laboratory<br/>value, referenceRange, interpretation"]
        SP["Specimen"]
        DR -- "result" --> OBS
        DR -- "specimen" --> SP
        DR -- "subject" --> PAT
    end

    APP["SMART app<br/>GET Observation?patient=&amp;category=laboratory"]

    PID --> IE
    OBR --> IE
    OBX --> IE
    SPM --> IE
    MSH --> IE
    ORC --> IE
    IE --> PAT
    IE --> DR
    IE --> OBS
    IE --> SP
    F --> APP

    C1["Corrected result arrives:<br/>OBR-25 / OBX-11 = C"] -.-> IE
    IE -. "update same resource<br/>status = corrected" .-> DR
```

## Field-level mapping that matters most

| HL7 v2 | FHIR R4 | Why it matters |
|---|---|---|
| OBR-25 result status (`P`, `F`, `C`, `X`) | `DiagnosticReport.status` (`preliminary`, `final`, `corrected`, `cancelled`) | Determines whether a clinician may act on the result |
| OBX-11 observation status | `Observation.status` | Individual results can be corrected inside a final report |
| OBX-3 observation identifier (LOINC) | `Observation.code` | The only reliable way to trend the same test across labs |
| OBX-5 value + OBX-6 units | `Observation.value[x]` by OBX-2 type: `valueQuantity` (NM/SN, UCUM units), `valueString` (ST/TX), `valueCodeableConcept` (CE/CWE) | Units missing or non-UCUM is common; never guess |
| OBX-7 reference range | `Observation.referenceRange` | Lab-specific; show as sent |
| OBX-8 abnormal flags | `Observation.interpretation` | Drives highlighting; don't re-derive in the app |
| SPM segment | `Specimen` | Collection time can differ from result time |

## Corrections and amendments

A corrected result must **replace** the earlier one in what users see, with the correction clearly marked. It must never show up as a second, separate result. That requires the interface engine to keep a stable identity per result, built from the filler order number (OBR-3) plus the observation code (OBX-3) and sub-ID (OBX-4), and to update the same FHIR resource. Don't key on OBX-1 (Set ID): it's only a position, and labs often renumber it in corrected messages. The app then:

- shows `corrected` and `amended` results with a visible badge and the time of correction,
- never caches a result in a way that would hide a later correction, and
- treats `cancelled` and `entered-in-error` results as withdrawn, not as missing data.

## Design decisions

[0002 FHIR R4 + US Core](../decisions/0002-fhir-r4-us-core-baseline.md)

References: [HL7 v2-to-FHIR mapping](https://build.fhir.org/ig/HL7/v2-to-fhir/) · [US Core Laboratory Result Observation](https://hl7.org/fhir/us/core/STU6.1/StructureDefinition-us-core-observation-lab.html) · [UCUM](https://ucum.org/)
