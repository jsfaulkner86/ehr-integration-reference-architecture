# Architecture

Five views of the same system, from the widest to the most specific. Each one is a single diagram plus the reasoning behind it.

| View | Question it answers |
|---|---|
| [System context](system-context.md) | What are the moving parts, and who owns each one? |
| [SMART EHR launch](smart-ehr-launch.md) | How does the app start inside the clinician's EHR session? |
| [SMART standalone launch](smart-standalone-launch.md) | How does a patient (or clinician) open the app on its own? |
| [Lab results data flow](lab-results-data-flow.md) | How does a result get from the lab system to the screen, and how do corrections follow? |
| [Per-EHR adapter layer](per-ehr-adapter-layer.md) | How does one app handle three vendors' differences? |

Diagrams are written in [Mermaid](https://mermaid.js.org/) so they render on GitHub and stay diff-able in pull requests.
