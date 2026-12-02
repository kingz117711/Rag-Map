# Portable source format

Each native source folder has a package.json with exact file paths, source hashes,
decoded hashes and decoded-pixel hashes. native-manifest.json is the original.
original/ retains SHA1-named client payloads including original RGT mip levels.
Textures decoded from BC7 are saved as lossless WebP (or PNG for minimaps) and
checked for an exact RGBA8 round trip. This preserves decoded source pixels; it
does not claim to reverse compression already present in the original client.

Native coordinates are X/Z horizontal and Y height. No game-world or scenery
scale trial has been applied. Terrain: little-endian float32, six values per
vertex (X,Y,Z,U,V,shade), non-indexed triangles. Models: float32 with the native
modelVertexStride, ten values in this snapshot. First six are position, UV and
shade; four trailing native values are preserved without guessing their meaning.
objects.json lists native model chunks (first/count/bounds) and foliage candidates.
Foliage includes shrubs/vines: it is NOT a list of confirmed trees. Non-foliage
is not a guaranteed building list. Classify and review models before resizing.

height.bin: width*height float32; walk.bin and tilecolor.bin: width*height bytes.
Native walkable value is 1; all values and disconnected components are retained.
lightuv.bin: two float32 values per terrain vertex; lightmap.bin: native RGBA8.
Tile UV and server-cell buffers are retained as source data, not reinterpreted.
Native water metadata stays in the original manifest; source NPC/warp scripts
and original shaders/animation behavior are not supplied by these static maps.

The pilot renderer flipped atlas V for both terrain and models. Match that source
convention explicitly in your engine; do not flip textures AND UVs a second time.
Bake sprite offsets from geometry and retain the trunk/building ground anchor.
Split long structures for correct depth/occlusion rather than hiding whole actors.
