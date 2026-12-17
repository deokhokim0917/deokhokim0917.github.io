# Devlog

## Day 1 · Dec 17

**Built**
- Procedural pose layer: aims the real skeleton's bones after the animation plays, so new motions use the same character in every view.
- True first person: the camera sits in the character's head and you see the character's own gloves (same model as 3rd person). The arms follow the camera, bob when walking and move for the jetpack and the rover. The helmet and backpack hide in first person. The body faces where you look.
- Swimming: the sea and lakes can be entered. Wading slows you down. In deep water you float with the helmet above the surface, tip forward and do freestyle strokes with a flutter kick, or tread water when still. Splash on entry, ripples, droplets.

**Bugs found and fixed today**
- Bone names lose their dots when loaded ("UpperArm.L" → "UpperArmL"). This froze the game in first person, so the lookup now handles both and the pose code skips missing bones.
- First-person eye was inside the suit collar; moved to visor height.

**Tested on the RTX 5060**
First person in open ground and looking down. Wading, then swimming in a lake (3rd person, side angle).

**Own feedback / next**
- Ground detail looks like camouflage blotches up close → Ground v3 (Day 16), maybe sooner.
- In first person you can't see your feet when looking down (camera ahead of the chest). Acceptable for now.
- Swim stroke reads well from behind; needs a side-view check.
- Day 2: sit, sleep (bed in the house, fade to morning), pick up, emotes, footsteps.
