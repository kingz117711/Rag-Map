# Ragna Tactics — map asset and build handoff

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
