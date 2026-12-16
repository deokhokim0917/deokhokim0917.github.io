# Deokho Kim · portfolio

Live at **https://deokhokim0917.github.io**

The landing page splits in two:

- **Résumé** (`resume.html`): one clean, printable page for a quick read.
- **Play** (`index.html#play`): a tiny low-poly planet. Walk the astronaut around it; every
  building is a chapter of my career, and the house is home base with my contact details.

Built with three.js. The planet, buildings, astronaut, trees and sky are all generated in code.

## Controls
WASD / arrow keys to walk · Shift to run · Space to jump (hold it in the air for the jetpack) · click the world, then move the mouse to look (Esc frees the cursor) · V switches 1st / 3rd person · scroll to zoom ·
E to go inside a building (Esc or the EXIT mat to leave) · click a sign (or **Places**) to walk there automatically · touch joystick on phones.

**M** opens the map: fly up to orbit and click any building or landmark to travel there. Walk up to the **rover** next to the house and press **E** to drive it (W/S, A/D, E to get out). A full day/night cycle lasts six minutes.

**▶ Tour** (or open `/#tour`) flies through every building with its card in about 40 seconds, for visitors who don't want to play.

## Add an experience
Everything lives in **`data.js`**. Copy one block in `items` and edit it:

| field | what it is |
|---|---|
| `id` | short unique name |
| `start` | `YYYY-MM`, newest shows first |
| `title`, `org`, `when`, `b`, `tags`, `links` | the text |
| `building` | `lab`, `classroom`, `workshop`, `office` or `pavilion` |
| `place` | the name on the building's sign |

A new item automatically gets its own building and path on the planet.
After editing, bump the `?v=` number on `data.js` in `index.html` and `resume.html`.

## Credits
Astronaut body, rig and animations: [Ultimate Space Kit](https://quaternius.com/packs/ultimatespacekit.html) by Quaternius (CC0). The helmet, visor, backpack and everything else in the world are built in code here.
