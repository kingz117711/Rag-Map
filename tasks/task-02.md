# task-02: Prontera & Izlude

## Mixed assignment: existing pilot included

**Prontera Culvert (`prontera-culvert`)** already exists from merged game PR #33. Inspect and improve the current implementation; do not rebuild or remove it by default. Other assigned destinations still require inspection of their current game state before adapting native scenery. Read the existing-map section in the root README.

Assigned maps: `prontera-culvert`, `prontera-culvert-2f`, `prontera-culvert-4f`.

Download the region archive once and reuse it for all assigned maps. Only implement the maps listed here. Read AGENTS.md, docs/NAVIGATION-POLICY.md and docs/SCALE-AND-VISIBILITY.md.

1. [Prontera Culvert](../briefs/prontera-culvert.md): inspect preview/source, propose the simplified layout, implement navigation and encounters, verify automatic movement/combat, then adjust buildings/trees and visibility. Submit an independent map checkpoint before starting the next map.
2. [Culvert Floodgate 2F](../briefs/prontera-culvert-2f.md): inspect preview/source, propose the simplified layout, implement navigation and encounters, verify automatic movement/combat, then adjust buildings/trees and visibility. Submit an independent map checkpoint before starting the next map.
3. [Culvert Deep Drain 4F](../briefs/prontera-culvert-4f.md): inspect preview/source, propose the simplified layout, implement navigation and encounters, verify automatic movement/combat, then adjust buildings/trees and visibility. Submit an independent map checkpoint before starting the next map.

Do not wait to finish the assignment before handing over a completed map. If blocked, record the map, reason, tests and next action; other completed maps remain reviewable. Share renderer/navigation changes with the integration owner; do not independently change global actor size, game balance or other regions.
