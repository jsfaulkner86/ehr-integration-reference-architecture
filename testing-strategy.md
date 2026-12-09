# Testing strategy

**No real patient data is used in any test, ever.** Testing moves through four layers, each catching what the previous one can't.

## 1. Conformance: does it follow the standards?

- Run the app's flows against [ONC Inferno](https://inferno.healthit.gov/) test kits for **SMART App Launch** and **US Core**. This shows how a certified server is *supposed* to behave before the team meets a real one.
- Use the [SMART Health IT launcher](https://launch.smarthealthit.org/) for fast, registration-free EHR launch and standalone launch tests during development.

## 2. Vendor sandboxes: does it work with each EHR?

| EHR | Sandbox | Test data |
|---|---|---|
| Epic | [Epic on FHIR sandbox](https://fhir.epic.com/) | [Published test patients and portal users](https://fhir.epic.com/Documentation?docId=testpatients) |
| athenahealth | [Preview environment](https://docs.athenahealth.com/api/guides/testing-sandbox), practice `195900` | Published `Sandboxtest` patients |
| eClinicalWorks | [Developer Portal sandbox](https://fhir.eclinicalworks.com/ecwopendev/getting-started) | Per portal documentation |

Every vendor difference found here becomes an adapter test and a line in the [comparison matrix](playbook/ehr-comparison-matrix.md).

## 3. Lab result edge cases: is the display clinically safe?

Build a synthetic test set (with [Synthea](https://synthetichealth.github.io/synthea/) for patients, plus hand-written HL7 v2 messages) that covers at least:

| Case | Expected behavior |
|---|---|
| Final result, all fields present | Value, units, range and flag shown exactly as sent |
| Preliminary then final | One result, updated in place, status visible |
| Final then corrected (OBR-25 / OBX-11 = `C`) | One result, marked corrected with time; never two results |
| Cancelled / entered-in-error | Shown as withdrawn, not as missing |
| Missing units or reference range | "Not provided"; no guessing |
| Non-LOINC local code | Displayed with its text; flagged upstream |
| Multiple OBX in one report | Grouped under the report, in order |
| Patient with long history | Paging works; performance acceptable |

The companion repo `hl7v2-lab-results-to-fhir` demonstrates the v2-to-FHIR side of these cases on synthetic messages.

## 4. Production verification: does it work at this site?

Covered by the [go-live readiness checklist](playbook/go-live-readiness.md): capture each site's production discovery documents, run end-to-end launch tests with a site-provided test patient, and get clinical sign-off on the display.

## Environments

`local` → `sandbox` (vendor + Inferno) → `pilot site` → `production`. Promotion needs the previous layer's tests green and recorded. Configuration differs per environment; code doesn't.
