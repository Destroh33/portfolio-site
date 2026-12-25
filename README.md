# krishna-tholudur.vercel.app

A building where every floor is a project. You start in the lobby and the elevator goes up as you scroll. The List button shows the same projects with no 3D. Astro, three.js, and dioramas made with Blender's Python API.

## Run it

```
npm install
npm run dev
```

## Change the words

Each floor is one file in `projects/`. Edit it while `npm run dev` is running and the page updates by itself.

| Field | What it does |
|---|---|
| `title`, `role` | The heading and the bold line under it |
| `order` | Lower numbers come first, closer to the lobby. Gaps are fine |
| `kind` | `game`, `app` or `research`, used by the filter |
| `show` | `false` hides the floor |
| `background`, `text`, `accent` | The colors for that floor, and for its strip in the list |
| `air` | What floats around in the room: `dust`, `embers`, `stars`, `leaves`, `bubbles` or `none` |
| `video` | A YouTube embed link. Adds a Watch button |
| `links` | Buttons. The first one is the solid one |
| `highlights` | An optional bullet list. `[]` for none |
| below the second `---` | Your blurb. Leave it empty and nothing shows |

### Writing the text

Two to four full sentences: what the game is, then what I made, with real names and numbers. No slogans, no puns on the building, no lists of short fragments. If someone else drafts it, start from my own description and keep it close to word for word.

The lobby, arcade, roof, about and contact text is in `src/pages/index.astro`. Games in the arcade and the itch.io table come from `projects/games.json`, with covers in `public/covers/`.

## Add a project

```
npm run new-project "My Game"
```

It's on the site right away, on a "coming soon" floor. Then make its diorama in `tower/dioramas/my-game.py`:

```
npm run look my-game       quick picture in tower/looks/, about 20 seconds
npm run diorama my-game    final lighting, a few minutes
```

The floor buttons, building map, project list and llms.txt pick it up on their own. The first run needs Python 3.13 and downloads Blender as a Python package.

## How a floor is made

The room is 8 wide (x), 6 deep (y, front is -3) and 3.7 tall (z). The door to the elevator is in the left wall from y -2.95 to -1.75, so keep that corner clear. Every model is made in code, so all the floors look like they belong together:

- `tower/kit.py` has the shapes: `box`, `cyl`, `ball`, `soft` (rounded blob, the main one for characters), `cap` (rounded stick), `tube`, `lock` (pointy strand for hair and leaves), `lathe`, `poly`, `ribbon`, `text`
- `glow=3` on any shape makes it light up
- `room`, `world`, `lamp` set the walls and the light
- `tower/people.py` has the characters. `person((x,y,z), yaw, shirt='#c8321f', name='bob')` makes one that breathes, looks at the mouse and jumps when you click it. `head_=` swaps in a different head
- `rock`, `cloud`, `cabinet`, `crate`, `trophy` and more are in `tower/props.py`

`with node('name', pivot, move=[...], poke='...')` makes something move. `joint` is the same thing inside a character, so an arm can wave while the body jumps.

| `move` | Fields |
|---|---|
| `bob`, `hop`, `pulse`, `glow`, `breathe` | `a` amount, `s` speed, `ph` offset |
| `swing`, `spin` | `ax` axis (x, y, z), `s` speed, `a` angle for swing |
| `wave` | `ax`, `a`, `s`, and `every` for the seconds between waves |
| `path` | `pts` points, `s` speed, `off` head start, `face=1` turns to face forward, `bank`, `lane`, `fires` names an arm that kicks back each time the trip starts over (`ax` is the axis it turns on). Also pass `travels=True, place=(x,y,z)` to `node` |

`poke` is what happens on click: `jump`, `spin`, `burst`, `flash`, `shake`, `boost`, `cheer`.

What I'm wearing on each floor is in `tower/dioramas/wear.py`. Add a function there, put it in `HEAD` (or `HAND`) under the project's file name, and run `npm run diorama wear`. Floors without one just get no outfit. The city, clouds and stars behind the building are in `src/scripts/sky.js`.

`tower/.venv/Scripts/python tower/check.py my-game` lists things that would look like glitches: inside out surfaces, holes, faces that flicker, and parts that poke out of the room. `tower/clip.py my-game` plays the motions and lists parts that pass through each other. Some are meant to touch, like feet on a floor.

Lighting is rendered once into a texture, so the page never computes a light. That's what keeps it fast on phones.

## Lidarcaster

`public/lidarcaster/` is a playable build of the game, linked from its floor. After changing the game, run `node lidarcaster/build.mjs ../Lidarcaster` to update it. The page around the game (start screen, phone buttons) is in `lidarcaster/`.
