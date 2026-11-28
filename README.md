# Christmas Craft — Minecraft Bedrock 1.26.60

A Christmas-themed resource-pack project with a deliberate **50% vanilla Minecraft / 50% Christmas** art direction. Keep Minecraft's original pixel-art language, silhouettes, block readability and familiar shading while making the world unmistakably festive.

> **Current status: project scaffold only.** This commit creates the pack manifest, language strings, art direction, asset checklist and validation/build tools. It does NOT yet contain the finished replacement textures, mob artwork, audio, animations or particles. Those assets must be added and tested before this is a playable Christmas overhaul.

## Target
- Minecraft Bedrock Edition, target version **1.26.60**
- Resource pack format: Bedrock resource pack (manifest.json)
- Pack folder is the repository root; do not nest the pack inside another folder when packaging.

## Planned content
- **Blocks:** festive spruce and oak, decorated leaves, snow-dusted foliage, icy details, holiday lanterns, candy-cane accents and present-style storage blocks.
- **Items:** wrapped gifts, festive item icons and seasonal details while retaining vanilla silhouettes.
- **Mobs:** Santa-inspired villagers, snow golems, foxes, wolves, cats, farm animals, hostile mobs, iron golems and polar bears.
- **Environment:** snowflake particles and winter ambience.
- **Interface:** festive menu/inventory artwork, buttons, icons and readable text.
- **Audio:** original, rights-safe Christmas-style sound effects and ambience, wired to valid Bedrock sound definitions.
- **Animations:** compatible entity animations and controllers connected through the correct client entity definitions.

## Critical texture rule
A file existing in the repository does not prove Minecraft uses it. Every replacement must match the exact vanilla resource path and filename for this version, preserve dimensions/format/alpha/atlas UV layout, be referenced by the relevant definition when required, be packaged in the mcpack, and be checked in-game with the pack enabled and given suitable priority. Do not mass-recolour arbitrary PNG files or overwrite atlases without understanding their UV maps.

## Build and validate
Run: `python tools/validate_pack.py .` then `python tools/build_pack.py .`. The build script creates `dist/Christmas_Craft_Bedrock_1.26.60.mcpack`. Structural validation cannot replace an in-game test.

## Source assets needed
To create the complete texture set accurately, provide the **vanilla Bedrock 1.26.60 resource pack ZIP** as a local build input. Do not commit the entire vanilla pack. Use it to compare exact paths, dimensions and atlas layouts; commit only original Christmas-created assets and project metadata.

See docs/ART_DIRECTION.md and docs/ASSET_CHECKLIST.md.
