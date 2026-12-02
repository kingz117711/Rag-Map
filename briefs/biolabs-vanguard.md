# Biolabs 3F · Vanguard Hall

Destination: `biolabs-vanguard` · region `rachel-lighthalzen` · Dungeon · Base level 136–144.

## Source decision

Game code: `lhz_dun03n`. Exported source: `lhz_dun03`.
Match status: **authored-shared-variant**. This is an asset match, not a visual approval.
The game code is an authored variant, not a separate client map. Use a distinct section/arrival route and encounter arrangement from the shared native source; do not invent an official source ID or silently ship an indistinguishable copy.

Files: `source-assets/lhz_dun03/package.json`, `native-manifest.json`, `objects.json`, any cached minimap (see package.json), native geometry/navigation, portable lossless textures and original hashed payloads. Extract the matching region release package first.

## Requested appearance

Transcendent melee and support test chambers preceding the core.

This text describes the game’s requested identity. Windmills, shrines, canals or other set dressing named here are requirements to inspect, not proof that the client source contains them. Record missing scenery and choose a reviewed source asset rather than fabricate a claimed native match.

## Layout and encounters

Preserve the original floor, rooms and corridors in source assets. Revise the playable routes, joins, stairs and room sizes under docs/NAVIGATION-POLICY.md for automatic farming. Audit original components and transitions, documenting the derived layout and any excluded component.

Reuse current game species: `seyren`, `howard`, `margaretha`. Their native sprite paths and hashes are in `catalog/actor-dependencies.json`; retrieve them from the game repository. Preserve levels, population tuning, rewards, IDs, party logic and the four-hour offline cap. Do not enable staged mobs from asset catalogs.

Legacy bounds `{"x": 76, "y": 60}`, arrival `{"x": -46, "y": 36}` and hunting anchors in `catalog/destinations.json` are references in OLD GAME coordinates. They are not already registered to native source cells. Choose and verify the source-to-game transform and valid floor anchors explicitly.

## Scale and visibility gate

PENDING DESIGN REVIEW — buildings AND trees. Keep the existing character-to-mob proportions. Do not copy the experimental blanket environment/tree multipliers. Review building height, door/step size, canopy width, spacing, roofs, foreground fading and actor visibility together. Show the same actor/mob beside trees and buildings at a fixed gameplay zoom. A size-only fix that hides combat is a failure.

## Acceptance before integration

- Source package passes `scripts/verify_assets.py`; geometry, textures and original hashes are present.
- Full native walk grid is retained; routes, islands/warps and holes are documented.
- Actor feet, model roots, terrain heights, camera picking and minimap agree.
- Buildings and trees are proportionate without obscuring mobs, players or exits.
- Native character/mob pixels, anchors, layering, relative sizes and animation timings remain intact.
- Arrival, all hunting pockets and boss area where applicable are reachable on floor.
- Source IDs, output files and shared-source adaptations are documented.
- Real desktop and phone gameplay captures show movement and combat at usable zoom.
- Game checks, affected navigation/save tests and browser checks pass after integration.

Status: **assets prepared; map implementation, scale approval and gameplay acceptance pending**.

## Native geometry reference

![Native source geometry](../viewer/previews/lhz_dun03.webp)

Approximate lighting; source proportions only. This is not a finished gameplay map or scale approval.

## Auto-navigation layout policy

Use native Ragnarok scenery and preserve each destination identity, but adapt the playable layout for automatic farming. Native routes are references, not mandatory topology. Author derived terrain/geometry separately; retain the original source and all components in the asset package. Document which components are used, joined or excluded and why. Never silently discard original rooms or islands.

Fields should use connected loops, broad hunting pockets and clear crossings. Dungeons should have a readable main route between combat chambers, fewer dead ends and adequate corridor width. Connect separated active areas with suitable visible passages/bridges or explicit transitions supported by the navigator. Extend small playable areas with matching terrain where current encounter zones do not fit; do not solve this by stretching scenery or shrinking actors.

Visible paths, collision, heights and the navigation grid must agree. Derive destination anchors from the reviewed layout, not old game coordinates. Target selection must exclude unreachable enemies; pursuit needs bounded retries and recovery. Every arrival, hunting pocket, boss area where applicable and exit must be reachable through documented routes/transitions. Verify automatic movement and combat before scenery polish. Preserve existing gameplay balance, stable IDs and character-to-mob proportions.

Batch completion: submit this map independently when its navigation, combat and visibility checks pass. Do not wait for the other maps in the assignment.
