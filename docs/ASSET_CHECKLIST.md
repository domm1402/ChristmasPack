# Asset completion checklist

Only check an item after the asset is present, referenced correctly and tested in Bedrock 1.26.60.

## Foundation
- [ ] Confirm vanilla 1.26.60 source paths and dimensions
- [ ] Pack icon (256x256 PNG)
- [ ] Manifest imports without warnings
- [ ] Pack appears in settings and activates

## Textures
- [ ] Festive block textures
- [ ] Festive item icons
- [ ] UI textures and menu artwork
- [ ] UV-safe entity textures
- [ ] Particle textures present and referenced
- [ ] No missing texture warnings or accidental vanilla-only output

## Mobs
- [ ] Villager / Santa-inspired villager
- [ ] Snow golem
- [ ] Fox, wolf and cat
- [ ] Cow, pig, sheep and chicken
- [ ] Zombie, skeleton, creeper and witch
- [ ] Iron golem and polar bear

## Audio and animation
- [ ] Original bell/chime sound asset
- [ ] Sound definitions reference real files
- [ ] Ambient audio assets and event wiring
- [ ] Entity animation JSON parses
- [ ] Controllers and client entity references connected
- [ ] No missing sound or animation references

## Release
- [ ] Validator passes
- [ ] mcpack archive opens with manifest at root
- [ ] Test in Bedrock 1.26.60 with pack enabled and correct priority
- [ ] Verify changes in a fresh and existing world
- [ ] Record limitations and release notes
