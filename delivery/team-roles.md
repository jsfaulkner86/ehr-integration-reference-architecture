# Team roles

**R** = responsible (does the work) · **A** = accountable (signs off; one per row) · **C** = consulted · **I** = informed

| Activity | Integration architect | Developers | QA | Site IT / integration | Site clinical lead | EHR vendor |
|---|---|---|---|---|---|---|
| Scope, API and scope list | **A** | C | I | C | C | I |
| Architecture and decision records | **A**/R | C | I | C | I | |
| App and adapter build | **A** | R | C | | | |
| v2 interface and mapping (upstream) | C | | C | **A**/R | I | C |
| Vendor registration | **A**/R | C | | C | | R |
| Sandbox and conformance testing | **A** | R | R | | | |
| Security review | **A** | R | C | C | | C |
| Site enablement / activation | C | | | **A**/R | I | C |
| Clinical validation of display | C | | R | C | **A** | |
| Go-live decision | R | I | C | C | C | I |
| Production support | **A** | R | | R | I | C |

The **go-live decision** is accountable to the customer's sponsor, outside this table. The architect is responsible for bringing it a complete [readiness checklist](../playbook/go-live-readiness.md).

## What the architect does day to day

- Holds the design: keeps decision records current and says no to changes that break them.
- Unblocks developers on vendor behavior, using sandbox evidence instead of guesswork.
- Runs the registration tracks and the risk register, and raises timeline risk early.
- Translates between clinical leads, site IT and the development team.
