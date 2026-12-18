# Design bible: the planet game

One page that every feature gets checked against. If something doesn't fit here, it doesn't go in (or this page changes first).

## The fiction
- You are an astronaut sent to look after a **tiny planet** (radius 56 m; you can walk around it in about 3 minutes).
- The **plants were seeded from your ship's seed vault**: grass, flowers, oaks, pines and cacti, plus fruit trees bred for space (Moon Peach, Comet Plum, Nova Apple, Star Pear). That's why the flora looks familiar.
- **The animals are native and alien.** There are no Earth animals. Everything that moves has something that marks it as not-from-Earth: glow, translucency, odd anatomy or floating.
  - Skyflutters (see-through glowing-vein wings, ribbon tails), glowbugs, crater beetles, orbit darters, starspot beetles.
  - Puffs: floating jelly-balloons that drift in flocks and call to each other.
  - Space fish in the seas.
- **Crystals, arches and the lander** are the planet's own geology and your arrival.
- **The buildings are chapters of my career** (Home, Research Lab, Club Workshop, Circuits Classroom, Advising Office). The game is also my portfolio, and recruiters must always be able to read it.

## Pillars
1. **Cozy, not empty.** Something small to do every few steps: catch, fish, shake, pick up, sit, wish.
2. **Hand-made, believable.** Things behave like objects: they fall, bounce, sway, make sound, leave footprints.
3. **Readable in 10 seconds.** A recruiter who never plays games can press Play, walk into a building and read.
4. **Calm screen.** A minimal HUD. Help goes on H, menus open on keys, and no clutter or achievement spam.

## Scale and speed (m/s): one table in code (`SPEED`)
| thing | speed | note |
|---|---|---|
| sneak (bug net) | 1.05 | never scares bugs |
| walk | 2.1 | Walk clip at ~1.3× (clip authored for 1.44 m/s at our scale) |
| run (Shift) | 5.0 | Run clip at ~1.0× (authored for 5.06 m/s) |
| wade / swim | 1.6 / 1.4 (run 2.6 / 2.0) | |
| rover | 12 forward, 4 reverse | 0→12 in ~4 s, brakes hard |
| jetpack | vertical boost | gravity 7.2 m/s² (lighter than Earth) |

Rule: **animations are played at the rate their feet were authored for** (measured planted-foot speed), so feet never slide. Footsteps (sound, dust, prints) fire on the measured contact frames (Walk 54% / 98%, Run 17% / 63%).

## Time
- One day = 6 minutes. Morning starts at 0.27.
- Weather changes every 1–4 minutes. The first ~3 minutes are always clear.
- Fruit regrows after one day.

## Sound palette
- **Synthesised and soft:** wind, rain, waves, puff calls (rising "hoo-wee"), glassy night chimes, thunder, crunchy footsteps by surface.
- **Never:** Earth birdsong, crickets, licensed music.

## HUD rules
- **Top bar:** name card, view toggle, Tour, Map, Places, Résumé, sound.
- **Bottom:** one short help line that fades once you move, and the "H · Controls" chip.
- **Prompts** are always "Key · Verb the thing", for example "E · Shake the tree".
- **Panels** (Pockets, Journal, Controls) share one style. Esc closes any of them.

## Honest gap list (what stands between this and a store page)
- **Motion:** turning in place, starts and stops, landing, idle variety, IK feet on slopes. *(Planned: its own day.)*
- **Neighbours:** someone to talk to. They must fit the fiction: robots and native creatures, not Earth animals.
- **Meaningful loop:** what fish, bugs, fruit and shards are *for* (crafting, decorating, a museum).
- **Settings, saves, controller support, audio mix, accessibility.**
- **A game-only build** without the résumé UI, and performance on low-end PCs.
