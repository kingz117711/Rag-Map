# Agent build order

1. Read your region file and destination briefs. Exact matches still need visual review.
2. Verify and inspect the decoded source, geometry preview, any cached minimap, texture atlas and model chunks.
3. Plan native layout registration, arrival, hunting pockets and any source warps.
4. Resolve building AND tree proportions, canopy/roof footprints, spacing and
   visibility with a normal actor/mob pair. Do not shrink actors to fit scenery.
5. Integrate only assigned destination files in the game; coordinate renderer work.
6. Check movement, collision, feet/height, minimap, picking, combat, saves and phone view.
7. Submit real gameplay captures plus tests and a scoped PR. An asset export is not a playable map.

Batch by region. Prontera has nine destinations; Byalan/Mjolnir, Payon, Alberta,
Morroc and Al De Baran/Glast Heim have six each; Ant Hell/Pyramids and Geffen/Orc
have nine each. Split Juno/Hugel into its first and last six; split Rachel/
Lighthalzen into Ice/Sanctuary six and Biolabs six. This gives twelve agent batches.

Preserve each brief's requested identity, but do not assert that named windmills,
canals or shrines exist until source inspection. Record missing set dressing.
Authored variants need distinct sections/routes/encounters from their shared source.
The current three-map pilot is a reference implementation, not final proportion approval.
