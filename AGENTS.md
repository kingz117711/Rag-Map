# Map asset handoff rules

## Existing maps: improve the implementation already in the game

PR #33 in Ragna-Tactics already integrated these three native-source map pilots:

| Destination ID | Map | Source | Assignment |
|---|---|---|---|
| `meadow` | South Prontera | `prt_fild08` | `task-01` |
| `forest` | Payon Forest | `pay_fild01` | `task-07` |
| `prontera-culvert` | Prontera Culvert | `prt_sewb1` | `task-02` |

For these maps, inspect the current Ragna-Tactics integration branch and existing renderer, assets and navigation first. Preserve and improve that implementation. Do not delete it, create a duplicate destination, or rebuild/replace it merely because it appears in this asset catalog. A replacement requires a concrete technical reason documented in the PR. Existing implementation does not mean final acceptance: check automatic navigation/combat, building AND tree proportions, spacing, canopy/roof occlusion and actor visibility. Keep current character-to-mob proportions and game balance.

For every other assignment, inspect the current game first too: these are existing game destinations whose native scenery needs implementation or adaptation, not permission to recreate IDs, balance or progression. Another agent may already have changed the destination since this handoff.

Task numbers refer to assignment files, not individual maps. To delegate the next group, change `task-01` to `task-02`, `task-03`, etc.; keep all shared instructions. Claim an assignment before editing and submit each map independently.

The current Git repository's AGENTS.md, task files and briefs take precedence over older brief snapshots bundled in release ZIPs. ZIPs provide source assets; read the latest repo notes before building. The three pilot maps remain in the inventory for review and improvement; none was removed from the game by this handoff.

Read your destination brief, catalog/destinations.json and docs/AGENT-HANDOFF.md.
This repo prepares assets; integrate gameplay in a separate scoped game branch.
Preserve source files and hashes. Write derived builds separately. Never commit
source-assets, release ZIPs, client archives, credentials or account files to Git.

All scale trials are paused. BOTH buildings and trees require calibration against
the existing actor/mob pair. Preserve their current relative proportions. Fix
canopy/roof footprint, spacing and visibility with scale; bigger alone is not done.

Exact source ID is not visual/gameplay approval. Six authored variants share source
maps and need explicit distinct layouts/sections; never pretend their IDs are native.
All native floor components are retained. Do not silently discard islands or rooms.

Use original geometry/textures/native sprite animations. Do not invent source
assets, replace missing bodies with another class, or expose staged mobs. Keep the
game's stable IDs, existing balance and progression, concurrent farming, deterministic
simulation, save migrations and four-hour cap. Do not add multiplayer/backend scope.

Coordinate shared renderer/navigation changes with the integration owner. A regional
agent owns its destination packages, not global sprite scale or other regions.
Document provenance, source-to-game transform, anchors, limitations and actual tests.

Read docs/NAVIGATION-POLICY.md: native paths may be revised for automatic navigation. This supersedes any requirement to preserve native playable topology. Default assignment is three destinations, two for complex layouts; each map has an independent review checkpoint and scoped commit/PR. Regional download archives are storage groups, not required build batches.
