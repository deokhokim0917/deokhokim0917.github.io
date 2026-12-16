# Deokho Kim · portfolio

Live at **https://deokhokim0917.github.io**

A cozy 3D engineer's desk (three.js) with an always-visible experience list, so anyone can read
everything without touching the 3D scene. Clicking an experience (or the glowing dot on its
object) glides the camera to that object and opens the details.

## Add or edit an experience
Everything lives in **`data.js`**. Copy one block in `items` and change:

| field | what it is |
|---|---|
| `id` | short unique name, e.g. `intern` |
| `start` | `YYYY-MM`, used to sort newest first |
| `title`, `org`, `when` | shown on the card |
| `b` | bullet points |
| `tags`, `links` | optional chips and links (`['GitHub repo','https://…']`) |
| `model` | an object for the desk: a file in `/models` without `.glb.txt`, or `'scope'` |
| `place` | `{x, z, ry, s}` position on the desk (x −0.9…0.9, z −0.3…0.3). Leave it out to put the object on the bookshelf. |

New 3D objects: download a free model (e.g. from polyhaven.com), compress it to `.glb`,
base64 it into `models/NAME.glb.txt` (`base64 -w0 NAME.glb > models/NAME.glb.txt`).

Tip: after editing `data.js`, bump the number in `data.js?v=3` inside `index.html` so browsers load the new file right away.

## Credits
3D models & textures: Poly Haven (CC0). Earth, Moon & stars textures: Solar System Scope (CC BY 4.0).
