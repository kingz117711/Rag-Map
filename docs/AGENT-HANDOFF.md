# Agent build handoff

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

Use tasks/README.md and catalog/tasks.json to choose an unclaimed assignment. Default: three maps per task, two in complex groups. Regional packages are download/storage groups only; agents do not need to build an entire region.

1. Read each destination brief, source preview, NAVIGATION-POLICY.md and SCALE-AND-VISIBILITY.md.
2. Sketch a connected gameplay layout using native scenery. Revise paths, joins and area size for automatic farming. Document departures from native topology.
3. Verify arrival, target reachability, pursuit, all hunting areas and exits before scenery polish.
4. Review buildings AND trees against the unchanged actor/mob pair: proportions, spacing, canopy/roof footprint and foreground visibility.
5. Submit one map checkpoint with gameplay evidence and relevant checks. Continue to the next assigned map after that checkpoint; do not hold all output until the batch is done.
6. Coordinate shared engine changes with the integration owner. Keep map changes scoped and preserve progression, species, saves and current balance.

Six authored destinations share sources; adapt them into distinct playable layouts. Exact source IDs are not visual or gameplay approval. The existing three-map pilot does not establish accepted scenery proportions.
