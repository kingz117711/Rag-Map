# Ragna Tactics — map asset and build handoff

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

Asset preparation for 81 game destinations, using 75 native client map sources.
This repository contains mappings, build briefs, manifests and conversion tools.
It does not implement new maps or change the game. Tree and building proportions,
spacing and occlusion are deliberately pending a later integrated build review.

Start with `MAPS.csv`, `catalog/destinations.json`, your `briefs/<destination>.md`,
and `docs/AGENT-HANDOFF.md`. Six authored IDs share native maps; they are labelled.
Existing character and mob sprites stay in the main Ragna-Tactics repository:
134 referenced actor textures were checked and pinned, not duplicated here.

## Local source export

Python 3 with Pillow and NumPy: `python -m pip install -r requirements.txt`.
Run `python scripts/export_client_maps.py --client "D:/Games/RagnaGo/Data"`.
The exporter reads only the selected cached map payloads, verifies every original
SHA1 and byte count, decompresses buffers, decodes textures losslessly and checks
pixel round trips and buffer dimensions. Original payloads including mipmaps are
retained beside decoded portable files. No login, account files or network access.

Run `python scripts/verify_assets.py` after export and
`python scripts/package_regions.py` to create the ten regional packages.
See `catalog/export-summary.json` and `catalog/package-index.json` for results.

## Distribution

`source-assets/` and `packages/` are ignored by Git. Store release packages as
GitHub Release assets, keeping metadata/briefs/tools in the repository. This avoids
repeated large binary history. Agent: clone this repo, download your region ZIP,
verify its SHA256 from package-index, and extract it into the clone root. Source
assets then appear under `source-assets/<native-id>/`.

`Start-Catalog.cmd` opens the local geometry preview/brief browser after packages
are extracted. It is a source reference, not a completed game map preview.

Original asset ownership stays with its owners; this conversion adds no licence.
No remote repository, release, deployment or completed map is implied by these files.

## Publish from your authenticated PowerShell

Run `Publish-Assets.cmd`. It verifies the packages, uses your existing
`kingz117711/Rag-Map` repository, pushes metadata and
previews, and uploads the ten archives to release `map-sources-v2`. Existing
release files are not overwritten. Run `Publish-Assets.cmd --verify-only`
to check packages without contacting GitHub.

Standalone tree/building sprites have not been mass-baked at an arbitrary size.
Native textured geometry is included; `scripts/bake_scenery.py` bakes explicitly
selected objects after the agent chooses and reviews their scale.

Repository: https://github.com/kingz117711/Rag-Map

## Small build assignments

Start at tasks/README.md: 31 assignments covering all 81 destinations, generally 3 maps each or 2 for complex groups. Review each map independently. Follow docs/NAVIGATION-POLICY.md to revise native paths for automatic farming. Ten regional archives organize downloads; they are not build batches.
