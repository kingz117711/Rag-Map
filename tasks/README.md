# Small agent assignments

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

Default: 3 maps per assignment; complex groups use 2. Each map has a separate checkpoint. Tasks can run independently once shared rendering/navigation interfaces are agreed.

| Task | Region | Maps |
|---|---|---|
| [task-01](task-01.md) | prontera | meadow, meadow-west, meadow-east |
| [task-02](task-02.md) | prontera | prontera-culvert, prontera-culvert-2f, prontera-culvert-4f |
| [task-03](task-03.md) | prontera | labyrinth-outer, labyrinth-2f |
| [task-04](task-04.md) | prontera | arena |
| [task-05](task-05.md) | byalan-mjolnir | byalan-grotto, byalan-dungeon, byalan-abyss |
| [task-06](task-06.md) | byalan-mjolnir | mjolnir-shaft, mjolnir-dead-pit, mjolnir-foundry |
| [task-07](task-07.md) | payon-alberta | forest, forest-bamboo, forest-ridge |
| [task-08](task-08.md) | payon-alberta | payon, payon-shrine, payon-sanctum |
| [task-09](task-09.md) | alberta-islands | sunken-quay, sunken-ship |
| [task-10](task-10.md) | alberta-islands | sunken-captain, turtle-shore, turtle-island |
| [task-11](task-11.md) | alberta-islands | turtle-palace |
| [task-12](task-12.md) | morroc | morroc, morroc-mesa, morroc-oasis |
| [task-13](task-13.md) | morroc | lair-badlands, lair-dunes |
| [task-14](task-14.md) | morroc | lair |
| [task-15](task-15.md) | ant-hell-pyramid | ant-hell, ant-hell-2f, ant-hell-hive |
| [task-16](task-16.md) | ant-hell-pyramid | pyramid-1f, pyramid-dungeon |
| [task-17](task-17.md) | ant-hell-pyramid | pyramid-crypt, sphinx-hall |
| [task-18](task-18.md) | ant-hell-pyramid | sphinx, sphinx-sanctum |
| [task-19](task-19.md) | geffen-aldebaran | geffen-cellar, geffen-dungeon, geffen-nightmare |
| [task-20](task-20.md) | geffen-aldebaran | orc-outpost, orc-village, orc-stronghold |
| [task-21](task-21.md) | geffen-aldebaran | orc-crypt, orc-dungeon, orc-altar |
| [task-22](task-22.md) | aldebaran-glast | clock-belfry, clock-tower, clock-basement |
| [task-23](task-23.md) | aldebaran-glast | glast-prison, glast-churchyard, glast-heim |
| [task-24](task-24.md) | juno-hugel | juno-gorge, juno-field, hugel-woods |
| [task-25](task-25.md) | juno-hugel | magma-dungeon, magma-2f, thor-volcano |
| [task-26](task-26.md) | juno-hugel | abyss-shore, abyss-lake, abyss-sanctum |
| [task-27](task-27.md) | juno-hugel | thanatos-gallery, thanatos-choir, thanatos-tower |
| [task-28](task-28.md) | rachel-lighthalzen | audhumbla-tundra, ice-dungeon, ice-sanctum |
| [task-29](task-29.md) | rachel-lighthalzen | rachel-nave, rachel-sanctuary, rachel-inner |
| [task-30](task-30.md) | rachel-lighthalzen | biolabs-1f, biolabs-2f, biolabs-arcane |
| [task-31](task-31.md) | rachel-lighthalzen | biolabs-vanguard, biolabs-crucible, biolabs-3f |
