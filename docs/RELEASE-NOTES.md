# Native map source handoff v2

Ten regional packages cover 75 verified native map sources for all 81 Ragna Tactics
destinations. Six destination codes are authored variants sharing native sources;
the mapping and per-destination briefs state that explicitly.

Each source includes original hashed client payloads, decoded native geometry,
lossless portable textures, heights, complete walk grids, geometry preview and any cached minimap, model
chunks and dependency/provenance manifests. Source CRC/hash checks and texture
pixel round trips are completed before packaging. Compare downloaded archives
with SHA256SUMS.txt and catalog/package-index.json before extraction.

Clone the metadata repository, download the assigned regional ZIP and extract
it into the clone root. Read its destination briefs and docs/AGENT-HANDOFF.md.
Existing character/mob sprites are referenced from the game repository rather
than duplicated. A selected-object source sprite baker is provided for agents.

Building sprites AND tree proportions, canopy/roof footprint, spacing and actor
visibility remain pending for the later build. Existing actor-to-mob proportions
must be preserved. These are source packages, not 81 implemented/playtested maps.
No source server scripts, original client shader fidelity or animated behavior
is claimed. Original asset ownership remains with its owners.

Version 2 adds the automatic-farming layout policy and 31 small assignments: normally three maps, two in complex groups, with an independent checkpoint per map. Original payloads remain preserved.
