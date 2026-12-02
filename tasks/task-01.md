# task-01: Prontera & Izlude

## Mixed assignment: existing pilot included

**South Prontera (`meadow`)** already exists from merged game PR #33. Inspect and improve the current implementation; do not rebuild or remove it by default. Other assigned destinations still require inspection of their current game state before adapting native scenery. Read the existing-map section in the root README.

Assigned maps: `meadow`, `meadow-west`, `meadow-east`.

Download the region archive once and reuse it for all assigned maps. Only implement the maps listed here. Read AGENTS.md, docs/NAVIGATION-POLICY.md and docs/SCALE-AND-VISIBILITY.md.

1. [South Prontera](../briefs/meadow.md): inspect preview/source, propose the simplified layout, implement navigation and encounters, verify automatic movement/combat, then adjust buildings/trees and visibility. Submit an independent map checkpoint before starting the next map.
2. [West Prontera Cloverfield](../briefs/meadow-west.md): inspect preview/source, propose the simplified layout, implement navigation and encounters, verify automatic movement/combat, then adjust buildings/trees and visibility. Submit an independent map checkpoint before starting the next map.
3. [Izlude Canal Causeway](../briefs/meadow-east.md): inspect preview/source, propose the simplified layout, implement navigation and encounters, verify automatic movement/combat, then adjust buildings/trees and visibility. Submit an independent map checkpoint before starting the next map.

Do not wait to finish the assignment before handing over a completed map. If blocked, record the map, reason, tests and next action; other completed maps remain reviewable. Share renderer/navigation changes with the integration owner; do not independently change global actor size, game balance or other regions.
