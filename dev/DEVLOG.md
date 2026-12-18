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

## Day 2 · Dec 17

**Built**
- Interaction system: E picks the closest thing (rover, then pickups, then the door or a seat, whichever is nearer).
- Sitting: the office bench, two new park benches on the village green, the house porch and the sofa inside. Procedural sitting pose on the real skeleton (thighs forward, feet down, hands on knees). Move or press E to stand.
- Sleeping: a new bed in the house. E · Sleep → lie down → fade → morning → "Good morning!" → stand up beside the bed.
- Pickups: 36 moon shells on beaches and 24 glowing star shards around crystal fields. Crouch to pick up, chime, toast with your count. Saved in the browser; they come back after 5 minutes.
- Emotes: 1 wave, 2 nod, 3 shake head.
- Footsteps: soft synthesised steps that change with the ground (grass, gravel path, sand, wood indoors, water). Only with sound on.
- Trees no longer grow inside "keep clear" zones (bench spots).

**Bugs found and fixed**
- The porch seat was unreachable (the door always won). It moved to the side of the porch and the closest target now wins.
- A potted plant blocked the foot of the new bed; moved to the corner.
- Auto quality stepped down while the window was in the background (the browser throttles to ~2 fps). It now ignores frames when the window isn't focused.

**Tested**
- On the RTX 5060: bench sitting and a shell pickup with its toast.
- Test browser: wave, porch sitting, sleeping and waking.
- Full regression passes.

**Own feedback / next**
- Pine trees look poor up close (dark cone plus sparse sprays). This moves up the list.
- The sitting pose's legs splay a little wide.
- I can't hear footsteps from here, so they're unverified by ear.
- Day 3: fishing.

## Day 3 — Dec 17 · Fishing (+ pine upgrade)
**Built**
- Pines v3: 8 tiers, two rings of drooping needle sprays per tier, a new hand-drawn needle texture, darker core.
- Fishing: stand on dry ground facing water, "F · Fish" prompt. Rod (graphite blank, cork grip, reel, guides), arcing cast, red/white bobber, sagging line, a fish shadow that circles in, nibbles with small dips, then a bite with a short window ("Now! Press F"). Too early or too late and it swims away. Reel in, then the astronaut holds the fish up over the helmet, and a catch card shows the species, size and rarity with a short note.
- 8 original species (Nebula Guppy, Comet Koi, Moonfin, Quark Minnow, Solar Bass, Lunar Ray, Aurora Trout, Pulsar Puffer); some are only out at night or by day. Rarer fish show up less often. Best sizes are saved.
- Sounds: plop, nibble, bite, win, lose (only when sound is on).

- After a catch the astronaut turns to face the camera and lifts the fish overhead with both hands for ~1.3 s before the card (fixed: turning to an exactly-opposite direction never rotated, now rotates about the up axis; gloves crossed over the visor, now wide apart and the fish sits between them).
- Camera spring arm: bushes between the astronaut and the chase camera pull the camera in front of them (a bush filled the screen at a fishing spot on the GPU).

**Tests**: dev/tests/fishing.py (now also shoots the hold-up pose), covering prompt → cast → wait → forced bite → reel → card → close → saved pocket. No errors. GPU (RTX 5060, 60 fps): full catch, card, re-catch shows "You caught" from the save. Full regression (err, grav, mdl, ow, rooms, actions) passed.

**Own feedback / next**: cacti and pine trunks can still sit close to the camera (bushes are handled). There's no on-screen collection list for fish yet (Day 5, pockets). The bite timing should feel tight but fair; it needs tuning by hand on a real GPU.

## Day 4 — Dec 17 · Bug net + Field Journal
**Built**
- Net (Animal Crossing-style): hold F to raise the net. While held you creep at 1.6 m/s, which never startles bugs. Release to swing: the hoop sweeps down the astronaut's centre line and catches anything in the scoop zone once the hoop reaches its height. A miss scares off every bug within 3 m. F picks the net when a bug is within 7 m or there's no water ahead, otherwise the rod.
- 8 original bug species with their own models and behaviour:
  - Butterflies: Sunset Monarch, Nebula Morpho, Comet Swallowtail and Dreamwing, flying by day (these reuse the existing butterflies).
  - Glowbug: blinking abdomen and halo, near water at night.
  - Crater Beetle: iridescent shell, six animated legs, wanders near rocks and keeps away from trees.
  - Orbit Dragonfly: veined wings, hovers then darts, over the shore.
  - Star Ladybird: white star spots, crawls on bushes.
- Shyness: calm bugs only flee from running, normal bugs flee from walking within ~3 m, and the dragonfly flees from walking within 4.6 m. The jetpack scares everything nearby. Fled or caught bugs come back later.
- Catch: the astronaut turns to the camera and holds the bug up in a glass jar (wings folded, glowbugs keep blinking), then the catch card shows size in mm.
- Field Journal (C): Fish, Bugs and Finds tabs. Caught entries show a portrait, best size and rarity. Uncaught ones show a silhouette and a habitat hint ("Around rocks", "Near water · night"). Finds counts shells, shards and mornings. The first catch shows a hint to press C.
- Camera spring arm now covers trees as well as bushes.

**Bugs fixed while testing**
- Butterflies all had NaN positions: I stored the species in `f.sp`, which was already their speed. Renamed the speed to `spd`.
- No catches: the swing plane went through the hand, about 0.4 m off-centre. Then thin-hoop tests missed when a rock nudged the player. Now it uses a scoop zone.
- Glowbug wings crashed the flee code (different wing format).
- Journal clicks were swallowed by the HUD layer (pointer-events).

**Tests**: dev/tests/bugs.py catches monarch, beetle, dragonfly, ladybird and glowbug (night) twice in a row. It also checks that running at a dragonfly makes it flee and that the journal opens and closes, with no errors. Close-up renders via `__t.snap`. Regression passes.

**Own feedback / next**: the GPU pane was throttled (1.5 fps), so the net's feel isn't verified by hand on a real GPU yet. Dragonfly wings could use a little colour. First person mostly shows the big gloves when looking down, so small bugs are hard to see in FP. That needs its own pass.

## Day 5 — Dec 17 · Fruit trees + Pockets
**Built**
- Fruit trees: every oak near home grows three fruit of one kind. There are four original kinds: Moon Peach (fuzzy, matte), Comet Plum, Nova Apple and Star Pear (glossy), each with its own lathe or sculpted shape, blush colour, stem and leaf. The hanging fruit are instanced, one draw call per kind.
- Shake (E at an oak): the astronaut pushes the trunk with both hands, and that one tree's trunk and leaves sway via an instance-matrix wobble that dies away. The fruit drop one after another, fall, tumble, bounce with a thud and settle as pickups. Fruit regrows after one day (6 min), or by the next morning if you sleep. An empty tree says "Nothing fell… the fruit grows back tomorrow".
- Pockets (I): 20 slots with stacks of 10, like Animal Crossing. Shells, shards and fruit all go there now (old saves are migrated). When full you get "Your pockets are full!". Click an item for its note, then Eat (fruit) or Drop (puts it back on the ground in front of you as a pickup).
- Eating: the astronaut raises the fruit to the visor with a crunch. Jetpack fuel becomes 2.2× for 2 minutes.
- Field Journal Finds tab now includes the four fruits.
- Camera: when obstacles squeeze it closer than 75% of its distance it rises and looks down over the helmet, and it never gets closer than 30%.

**Bugs fixed while testing**: the shake's "fired" flag lived on the tree, so a tree could only be shaken once; it now resets with each action. The test hook was counting the tree's own trunk as an obstacle.

**Tests**: dev/tests/fruit.py covers the shake prompt, three plums falling and landing, walking to and picking each (pockets plum:3), shaking the empty tree (correct message), the pockets UI, eating (boost 120 s, fuel 1.1 → 2.42), and dropping (back on the ground, pick-up prompt). No errors.

**Own feedback / next**: by a tree you mostly see its canopy. A proper fix is fading foliage near the camera (shader dither), which is worth doing in the visuals week. GPU check pending; the pane was hidden.

## Day 6 — Dec 17 · Weather + ambience
**Built**
- Weather that changes on its own: clear, cloudy, rain and storm (weights 50/25/17/8, each lasting 1–4 min). The first ~3 min are always clear so new visitors see the planet at its best. Changes ease in over ~10 s.
- What changes with the weather:
  - The sky dome greys (new `over` uniform), the sun dims, fog closes in during rain, and the final colour grade desaturates, darkens and cools the image. That grade change matters most, because most outdoor light comes from the environment map, which ignores the sun's intensity.
  - The fair clouds go grey and dark storm clouds fade in. Wind makes grass and trees sway harder (new `uWA` uniform in the sway shader).
- Rain: 5,000 streak quads in a box that follows the camera, wrapped in the shader, a fixed ~1.6 px wide and slanted by wind. Rain ripples land on water and ground (70 instanced additive rings), and the ground goes darker and shinier while wet, then dries slowly.
- Storms: jagged lightning bolts 45–95 m away with a sky and screen flash that flickers, and thunder delayed by distance.
- A rainbow appears opposite the sun after daytime rain (not at night).
- Meteor-shower nights (30% of clear nights): streaks cross the part of the sky you're looking at. Press 1 (wave) while one is visible to make a wish, and next morning star shards wash up on the beach near home.
- Ambience, all synthesised: wind (with gusts), rain (muffled indoors), waves near the shore, birds by day in fair weather, crickets at night, and thunder.
- Gameplay links: daytime bugs hide in rain, and fish bite ~40% sooner.

**Bugs fixed while testing**: the rain didn't draw because the single-sided streak quads faced away from the camera, so the GPU culled them. A reversed `smoothstep` in the rain fade was undefined behaviour. I also rewrote all 6 reversed `smoothstep` calls in the shaders into the safe form. The first rain was 1 px lines (invisible), then world-width quads (thick bars near the camera), and is now pixel-width streaks.

**Tests**: dev/tests/weather.py checks every state's values, a lightning flash, the rainbow, a meteor wish and the morning, with screenshots and no errors. GPU (RTX 5060): rain at 60 fps and a meteor visible in the night sky. Also verified on the GPU at real speed for the first time: net catches (monarch, beetle, ladybird) and the tree shake (3 plums picked).

**Fix (Dec 18)**: F chose the net whenever any bug was within 7 m, so standing at the shore near dragonflies could stop you fishing. Now with water ahead you get the rod unless a bug is within 3.5 m. Full regression passes (err, fruit, bugs, fishing, grav, mdl, ow, actions, weather, rooms).

**Own feedback / next**: sounds aren't checked by ear (I can't hear). Rain falls through roofs and the tree canopy (no occlusion), which is fine for now.

## Day 7 — Dec 18 · Polish and coherence
Deokho's feedback: it's in space, so why butterflies and birds? The car is slow but walking is fast, and motion is confusing. Think it through and make it a real game.

**Thought through first: dev/DESIGN.md (the design bible)**
- Fiction: the plants were seeded from the ship's vault, and the animals are native and alien. No Earth animals.
- Four pillars, one speed table, the sound palette, HUD rules, and an honest list of the gaps before a store page.

**Speeds, measured instead of guessed**
- Before: walking was 5 m/s (a jog) and played the *Run* clip above 3.4 m/s, so the astronaut was always running. The rover topped out at 6.2 m/s with 2.6 m/s² acceleration, slower than the player.
- I measured each clip's planted-foot speed in the browser: Walk 2.105 and Run 7.398 model units/s. At our world scale (0.684) that's 1.44 and 5.06 m/s.
- New `SPEED` table: walk 2.1 (Walk clip at ~1.3×), Shift run 5.0 (Run clip at ~1.0×), sneak 1.05, wade 1.6, swim 1.4. The rover does 12 m/s with stronger acceleration and braking and calmer steering at speed.
- Clip playback rate is now speed ÷ authored foot speed, so the feet don't slide. Bug shyness was retuned to the new speeds.
- Footsteps (sound, dust, prints) now fire on the clip's measured foot contacts (Walk 54% / 98%, Run 17% / 63%) instead of a distance counter.

**Alien fauna**
- Butterflies → **skyflutters**: see-through membrane wings, glowing veins and rims (emissive map, so bloom picks them up), trailing ribbon tails and a glossy glowing body. Renamed to Sunset Flutter, Nebula Glider, Comet Tail and Dreamwing (save ids unchanged). The journal portraits match.
- The gull flock → **puffs**: nine floating jelly-balloons with a pulsing bell, a glowing core that's brighter at night, six swaying tendrils and little eyes. They drift in a flock above the village.
- Birdsong → puff calls (a soft rising two-note "hoo-wee", panned to where the flock is). Crickets → glassy night chimes with bell-like inharmonic partials.
- Ladybird → Starspot Beetle, Dragonfly → Orbit Darter.

**HUD**
- One short help line ("WASD move · Shift run · Space jump · E interact · H all controls").
- A Controls card on H (Move / Do things / Menus / Express / Rover) and a small "H · Controls" chip.
- All prompts now read "Key · Verb the thing" ("E · Enter Home" instead of "Press E · Enter Home").

**Roadmap**: Day 8 is now Motion v2 (turns, starts and stops, landing, idles, foot IK). Neighbours must fit the fiction (a helper robot and native creatures). Day 11 gives collecting a purpose (a printer and a museum shelf).

**Tests**: full regression passes. err, fruit, bugs (shyness retuned), fishing, weather, grav, mdl (walk now plays **Walk**; before it was `walk:Run`), ow, drive, actions, climb (rover rolls over the rock at the new speeds) and rooms (all 4).

**Not yet verified on the GPU**: the browser pane was throttled (the window was behind others). Rover feel at 12 m/s still needs a real-speed drive.

## Day 8 — Dec 18 · Motion v2
**Why motion felt weird (diagnosis first)**
- Velocity was blended straight toward the input. Reversing slid the astronaut to a stop and snapped the body around, with no facing, turn rate or pivot.
- Standing still played the Wave clip every 17 s (waving at nobody).
- No foot placement: on slopes one foot floated and the other sank into the hill.
- Landings had a clip but no weight, and the jetpack looped "jump idle".

**Built**
- **Facing-based locomotion (third person).** The body turns toward the input at a limited rate: 12 rad/s from standing, 9 when walking, 6.5 when running. Speed builds only along where you face. Input far behind you means stop and pivot, then go. Acceleration is gentle from a standstill, braking is firm (15 m/s²). Turning on the spot plays small Walk steps. First person keeps camera-relative strafing.
- **Weight.** The body leans into acceleration and rocks back when stopping (from the measured acceleration). Landing gives a squash and stretch scaled by impact speed, plus a footstep thump and a dust ring on hard landings.
- **Idle life.** No more waving at nobody. After 4 s standing still, a small beat every 6–10 s: glance around, check the wrist panel, or stretch.
- **Head-look.** The neck (and a little of the torso) turns toward nearby bugs, the rover or a tree in reach, smoothed and within neck limits. A world-axis bone rotation keeps the animation underneath.
- **Feet on slopes.** Exact two-bone IK (knee placed from the bone lengths, pole on the side it already bends). The hips drop so the lower foot can reach, and each foot is planted on the ground under it. It fades out above a jog. (The first try reused the arm helper and bent straight legs into a crouch, so I replaced it.)
- **Jetpack pose.** Arms out for balance, legs together trailing back, blended in and out.
- **Camera.** Crystals, boulders and other large obstacles now also pull the camera in front of them.

**Tests**: new dev/tests/motion.py:
- Turning from standstill: speed 0 → 2.1 with Walk steps during the turn.
- Reversing: speed held at 0 through the pivot, then walking away.
- Stopping: lean −0.10.
- Idle beats wrist, stretch and look all play.
- Jetpack: pose weight 0.88.
- Hard landing: squash 0.95.
- Slope 0.74: feet planted at +0.16 / −0.22 m.
- Head turns 0.51 rad toward a bug at the side.

Photos: slope with IK off vs on (one foot sinking vs both planted).
Full regression passes: err, motion, fruit, bugs, fishing, weather, grav, mdl (the wave check now uses the 1 emote, since idle waving was removed on purpose), ow, drive, actions, climb, tour, view and rooms.

**Not yet**: the feel needs a real-time check on the GPU (the pane was throttled at 0 fps). Indoors still uses the older movement (small rooms, lower priority).

## Day 9 — Dec 18 · Neighbours
**Built: three original residents that fit DESIGN.md (no Earth animals)**
- **Pip**, the helper robot. A glossy white hover body with an orange ring, ear discs, antenna and little arms. Its screen face is a canvas texture with eye expressions (idle, blink, happy, wow, talk, sleep). A hover thruster glows underneath.
  - It patrols points around home (keeping off the rover's parking spot) and turns to look at you within 5 m.
  - If you're closer than 1.9 m and not talking, it drifts back while still facing you.
  - It flies home and parks at night ("zz").
  - When you drive the rover near it, it **rises to 2.6 m** and its collider switches off, so the rover passes underneath.
- **Moss**, a native grazer.
  - Its mossy shell has vertex-noise colour and bumps, a rim, and cyan crystals that glow brighter at night. Lavender skin, a long neck, a face with cheeks, and glowing eye stalks.
  - It walks on six legs in a tripod gait, grazes with its neck down and a slow munch, and lifts its head to look at you.
  - At night it lies down with its legs tucked.
- **Nib**, a native hopper.
  - A fuzzy mint-to-peach body (sheen), big glossy eyes, long ears with glowing bulbs and a glowing tail pom.
  - It hops in arcs with squash on landing, sniffs and perks its ears at you, and curls up asleep at night.
  - It flees (fast hops) from running, the jetpack, or a rover driving nearby.
- **Talking (E):**
  - A cream speech bubble in each neighbour's colour follows their head, with the text typed out and a voice per neighbour: Pip square-wave blips, Moss low sine hums, Nib quick triangle chirps.
  - First-meeting lines are remembered (saved when the introduction starts), then varied lines that depend on weather, night, and even how many shells are in your pockets.
  - A **conversation camera** eases to a side shot that frames you both, and your head turns to the neighbour.
- **Waving (1)** near them: Pip waves back, Moss nods, Nib bounces.
- **E priority:** a neighbour beats the rover only when clearly closer (by 0.8 m).
- **Rover:** it now parks facing the clearest open direction. On the GPU it went straight into the park bench, which felt broken. A test hook now reports what blocks the rover.

**GPU (RTX 5060, real time)**: talked to Nib with the conversation camera framing both. Rover 0 → 8.3 m/s in about 2 s on open ground and brakes to −3.7. Pip lifts over the rover. Moss checked in game.

**Bugs fixed while testing**: backing away and looking at you fought each other (fixed with a drift-without-turning slide). The rover blocked by Pip. Pressing E at the rover talked to Pip. The bubble overlapped the hint bar. A declaration-order crash caught before shipping.

**Tests**: new dev/tests/npc.py covers placement, all three conversations (prompt, intro lines, close), a second visit, the wave reaction and night sleep, plus close-up photos via `__t.snapNPC`.

Full regression passes: err, npc, fruit, bugs, fishing, weather (the morning-wish check now waits for the message instead of a fixed 4 s), mdl, ow, drive, actions, tour and rooms (all 4).

**Next (Day 10)**: real dialogue with topics. Pip can talk about each of Deokho's projects (a recruiter-friendly way into the résumé). Moss and Nib get small favours.

## Rebuild: everything visible is now modelled in Blender (Dec 18)

Feedback: the buildings, trees and characters were all simple shapes stuck together. So the visible world is being rebuilt as real models, made in Blender from scripts in `dev/blender/`, in an original style for this planet called **Seedpod**: buildings are printed by the colony's 3D printer (ridged regolith shells), topped with a glazed petal cap in one colour per building, with copper fittings, arched doors, amber portholes, leaf-shaped solar panels, lanterns and moss.

- **Buildings (all 5):** Home is an acorn pod with a porch, greenhouse and sprout chimney. The Research Lab is a bulb with a glass crown and a 4-mic array sculpture (the research). The Club Workshop is a pea pod split open with benches and an oscilloscope. The Circuits Classroom is a flower-bud glass dome with lab benches inside. The Advising Office is a sprout tower with a working clock and a notice board with 9 cards (9 advisors).
- Doors, porch and bench seats, colliders and new wooden sign posts are fitted to the new shapes.
- **Neighbours:** Pip is now a printed robot like the buildings (glazed cap, copper bezel and a screen face that still shows its expressions). Moss and Nib are native creatures with one-piece smooth bodies. Arms, neck, legs, eyes and ears are separate joints, so all their old behaviour still plays.

**Tests:** err, actions (porch sit, sleep), rooms (all 4 buildings entered through the new doors) and npc (talking, waving, night sleep) pass.

**Next:** trees, bushes, flowers, rocks, crystals and props in the same style.
