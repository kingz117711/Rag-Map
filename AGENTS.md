# Map asset handoff rules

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
