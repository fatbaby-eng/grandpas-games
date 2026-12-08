# Baker's Undersea Adventure: handoff

A complete brief for whoever (or whatever) picks this project up next. Everything
needed to run, understand, change and ship the game is in the repository; this
file is the map.

- **Repository**: https://github.com/fatbaby-eng/grandpas-games (public), branch `main`
- **This game**: folder `bakers-undersea-adventure/` (a sibling game, Peek-a-Boo, lives in `peek-a-boo/`)
- **Owner**: Todd Boswell. Players: his grandchildren, ages roughly 5 to 8, with a grown-up nearby.
- **Status (8 Dec 2026)**: complete and playable start to finish. All art painted. Voice is placeholder.

---

## 1. What the game is

A gentle 2D point-and-click adventure in the spirit of Humongous Entertainment's
*Freddi Fish* games. Baker the Fish must find the Great Conch Shell before the
Founder's Day Festival. Barnacle Bill the whale took it by accident and is not a
villain; the ending is helping him return it.

Design rules that must hold in any change:

- **No fail states.** No death, no timers that lose, no item that can be lost, no
  dead ends. There are two independent routes to the shell (Bubble Helmet route via
  the Kelp Forest; Lantern + Crowbar route via the Sunken Ship), so no single
  scene can block progress.
- **Everything optional is optional.** Five side quests, four mini-games, humour
  hotspots: none are required. Mini-games show a Skip button after 30 s or 3 slips,
  and skipping still grants the reward.
- **Hints.** A hint bubble appears after 3 minutes without progress (toggleable), and
  the `?` button gives one on demand. Grandma Grouper's hints get more explicit the
  more you talk to her.
- **Tone.** Warm, silly, underwater puns, at most two sentences per dialogue box. No
  sarcasm, nothing scary or mean.
- **Content is data.** No dialogue, hint, puzzle or item lives in code. It is all in
  `game/content/*.json` and shared by both builds.

## 2. Two builds, one content set

| Build | Entry | Use |
|---|---|---|
| **Web** (primary) | `web/index.html` | Plain HTML5 canvas, no framework, no build step. Works from a double-click, a web server, GitHub Pages, phones and tablets (mouse and touch). This is the one with the painted art. |
| **Python / pygame** | `python main.py` | The original. Still works, still tested, draws procedural placeholder art. Useful as a second reference implementation of the same content. |

Both read the same five JSON files. The web build gets them bundled into
`web/js/content.js` by `python tools/build_web.py`; **run that after any JSON
edit** or the web game will not see the change.

### Run and test

```bash
pip install -r requirements.txt          # pygame-ce, pytest (Python 3.11+)
python -m pytest                          # 38 tests, ~3 s
python main.py                            # Python build
python tools/build_web.py                 # bundle content + audio into web/
# then open web/index.html (or: cd web && python -m http.server 8000)
```

Tests cover the inventory, save/load round-trips, content integrity (every
dialogue/item/scene/character/minigame reference must resolve; 3+ humour hotspots
per scene; dialogue length), and a headless playthrough of both main routes, every
side quest, every humour hotspot, wrong-item use, hints and mini-game skip rules
against the real Python game object.

There is also a browser playthrough script that drives the web build with
Playwright (same routes, plus a check that every `walk_to` point lies inside its
scene's walkable floor). It is not committed because it depends on a local
Chromium; its shape is: load `web/index.html`, click New Game, then call the same
`scene.interact(hotspot, item)` calls the mouse would, asserting flags and
inventory. Recreate it if you change scene logic.

## 3. Layout

```
bakers-undersea-adventure/
├── main.py                    Python entry
├── game/
│   ├── content/               THE CONTENT (shared by both builds)
│   │   ├── scenes.json        5 scenes: walkable floor, spawn, hotspots, hints, palette
│   │   ├── dialogue.json      79 dialogue entries, 128 lines, choices, end actions
│   │   ├── items.json         12 inventory items, pickup lines, combine rules
│   │   ├── quests.json        quest tables, mini-game text, UI strings, ending slides
│   │   └── characters.json    9 characters + Pip + narrator: names, colours, sprite files
│   ├── engine/                Python engine (scene manager, dialogue, actions, save, hints…)
│   ├── scenes/                Python scene classes (ambient effects only; logic is data-driven)
│   └── minigames/             Python mini-games
├── web/
│   ├── index.html
│   ├── js/                    the web engine, one file per concern (see web/README.md)
│   │   ├── content.js         GENERATED from game/content by tools/build_web.py
│   │   ├── image_index.js     GENERATED: which painted files exist
│   │   └── voice_index.js     GENERATED: which voice clips exist
│   └── assets/
│       ├── audio/             music loops, SFX, voice/ (empty until recorded)
│       └── images/            painted art: backgrounds/, characters/, items/, props/, ui/, title.jpg
├── art/
│   ├── reference/             the original reference paintings
│   ├── gemini_raw/            the raw Gemini batch as received (sources for import_gemini.py)
│   ├── baker_poses/           11 extra Baker expressions, cut out, not yet used
│   ├── gemini-prompts.html    the art checklist/prompt sheet (all items now done)
│   └── GEMINI_PROMPTS.md      plain-text version
├── music/                     composed opening theme (instrumental, narrated, voice stem) + scripts
├── tools/                     build and asset scripts (see §7)
├── tests/
├── assets/                    Python build's placeholder assets
├── README.md, BACKLOG.md, VOICE_SCRIPT.md
└── HANDOFF.md                 this file
```

Scale: about 10,000 lines of Python and JavaScript, plus the JSON.

## 4. How the content works

### Scenes and hotspots (`scenes.json`)

Each scene has `walkable` (polygon; clicks outside it are clamped to its edge),
`spawn`, `palette`/`style` (used only by the Python placeholder painter), `music`,
optional `on_enter_once` (ran once per flag; the intro uses it), `hotspots`, and
`hints` (first matching condition wins).

Hotspot `type` is one of:

| type | keys | behaviour |
|---|---|---|
| `npc` | `character`, `dialogue` (id or `[{"if": cond, "id": ...}]`, first match), `counter`, `facing` | talk; `counter` increments each talk |
| `item` | `item`, `pickup_flag` (default `picked_<id>`) | pick up; hidden once taken |
| `humor` | `text` (string or list, cycles), `speaker`, `sound` | one-liner + bubbles |
| `exit` | `to`, `spawn`, `requires`, `blocked` (actions) | scene change if allowed |
| `object` | `on_click` (actions) or `dialogue` or `examine` | generic clickable |

Any hotspot may have `rect` `[x,y,w,h]` (1280x640 play area; the bottom 80 px is
the inventory shelf), `walk_to`, `visible_if` / `hidden_if`, `label`, `use`
(`{item_id or "*": actions or {"if", "actions", "else", "consume"}}`), and
`in_background: true` (web only: do not draw a prop because the painted background
already shows it; the rect is still clickable).

### Conditions

`{"flag": f}`, `{"not_flag": f}`, `{"has": item}`, `{"not_has": item}`,
`{"counter_gte": [name, n]}`, `{"counter_lt": [...]}`, `{"all": [...]}`,
`{"any": [...]}`, `{"not": cond}`. A missing condition is true.

### Actions

`set_flag`, `clear_flag`, `give_item`, `remove_item`, `inc`, `dialogue`,
`say` (+`speaker`, +`voice`), `goto` (+`spawn`), `minigame` (+`on_complete`),
`sound`, `music`, `toast`, `ending`, `save`, and `{"if": cond, "then": [...],
"else": [...]}`. Lists run in order.

### Dialogue (`dialogue.json`)

```json
"coral_intro": {
  "lines": [{"speaker": "coral", "text": "...", "actions": [...], "voice": "optional-file-stem"}],
  "end": [{"set_flag": "main_conch"}]
}
```

A line may carry `choices: [{"text", "next", "actions"}]`. Line actions run when
the line shows; `end` runs when the last line is dismissed. Voice: a line plays
`assets/audio/voice/<dialogue id>_<NN>.ogg` (or its `voice` stem) if the file
exists; humour hotspots use `humor_<scene>_<hotspot>_<NN>`, pickups `pickup_<item>`.

### Key flags (the quest spine)

`main_conch` → `clue_kelp` → (`machine_fixed` gives `bubble_helmet`) or
(`clam_joke_done` / `pearl_returned` give `ship_key` → `treasure_room_open` → lantern,
crowbar, glasses) → cave needs `lantern` or `bubble_helmet` → `found_bill` →
`shell_freed` (helmet or crowbar on the shell) → `conch_shell` in inventory opens the
Festival Gate → `shell_returned` → DJ beat → `game_won` + ending slides.
Side quests: `crab_dance_done`, `recipe_quest` → `recipe_returned`, `met_shelly` →
`glasses_returned`, `chest_open` → `pearl_returned`, `shell_shiny`.

### Items (`items.json`)

`name`, `description`, `pickup` line, `icon`/`glyph`/`color` (Python placeholder),
and `combine: {other_item: {consume: [...], actions: [...]}}` for item-on-item use
(Shell Polish on the Conch Shell is the only one).

### Quests (`quests.json`)

`start_scene`, `tagline`, `ui` strings, `wrong_item_dialogue`, `generic_hint`,
`main_conch` and `side_quests` tables (documentation and future quest log; the
engine does not enforce step order), `minigames` text per game, `ending` slides with
conditions (each completed side quest adds a slide).

## 5. Web engine notes (`web/js/`)

| file | role |
|---|---|
| `util.js` | constants (1280x720, 60 fps notional, hint delay 180 s), conditions, text wrapping, polygon maths |
| `state.js` | `Inventory`, `GameState` (flags, counters, pos, play time), `Save` (localStorage key `bakers_undersea_adventure_save_v1`) |
| `audio.js` | HTMLAudio music loops / SFX / voice; starts after the first click (browser rule) |
| `art.js` | all drawing: painted-image lookup first (`Images.find`), vector fallback second. Characters, portraits, icons, props, backgrounds, cursors |
| `dialogue.js` | speech bubble with portrait, tail toward the speaker, choices |
| `actions.js` | the action interpreter |
| `player.js` | Baker: walk, facing, idle/talk/swim frames |
| `scene.js` | data-driven scene: visibility, hit testing, walking then interacting, item use, ambience (cave darkness, festival confetti) |
| `minigames.js` | Bubble Catch, Shell Puzzle, Crab Dance, DJ Beat; shared skip rules |
| `ui.js` | inventory shelf, buttons, toast, hint bubble |
| `game.js` | modes (title / playing / paused / minigames / ending), input routing, canvas scaling, save/load, title screen |

Painted asset lookup, by filename (all optional; drawn fallback otherwise):
`title.jpg`, `backgrounds/<scene>.jpg`, `characters/<id>.webp` (+`_talk`, `_swim`),
`items/<item>.webp`, `props/<hotspot id>.webp` (`signpost.webp` serves every exit),
`ui/logo.webp`, `ui/cursor_{arrow,hand,eye,talk}.webp`. `.png` works too.
Characters are drawn **facing right** in their files; the engine mirrors them.

Keyboard: Esc menu, H hints, M mute, F1 hotspot outlines (debug), arrows in mini-games.

## 6. Art pipeline

Style: children's storybook, soft painterly, big glossy eyes, soft dark outlines.
Reference set in `art/reference/`. Every asset the game needs is listed in
`art/gemini-prompts.html` with the exact prompt that produced it, the reference
image to attach, and the filename. All are done; the sheet remains the spec if
anything is regenerated.

To add or replace a painted asset: save it on plain white (or transparent), cut it
out with `python tools/cutout.py SRC OUT.png x y w h` (OpenCV GrabCut), or add a line
to `tools/import_gemini.py` and re-run it, then `python tools/optimize_images.py`
(WebP, size caps) and `python tools/build_web.py`. Backgrounds are 1280x640 JPG
with an open sandy floor in the bottom third; hotspot rects are placed over whatever
the painting shows and marked `in_background`.

## 7. Tools

| script | purpose |
|---|---|
| `build_web.py` | bundle JSON → `web/js/content.js`, copy audio, write image and voice indexes. **Run after every content/asset change.** |
| `import_gemini.py` | sort a Gemini batch from `art/gemini_raw/` into slots (mapping table at the top) |
| `cutout.py` | GrabCut cut-out of one image |
| `keyout.py`, `clean_sidney.py`, `make_kelp_background.py` | earlier, numpy-based cut-out helpers; kept for reference |
| `optimize_images.py` | PNG → WebP with per-folder size caps; recompress JPGs |
| `build_prompt_sheet.py` | regenerate `art/gemini-prompts.html` |
| `compose_theme.py` | synthesise the opening theme from a score (numpy; ffmpeg for MP3/OGG); `--voice-dir` mixes narration |
| `export_voice_script.py` | write `VOICE_SCRIPT.md` (every line with its clip filename) |
| `make_placeholder_assets.py` | the Python build's placeholder images and synthesised audio |

## 8. Audio and voice

- Music: `underwater` (composed theme loop, 24 s, in `assets/audio/underwater.ogg`)
  plays on the title screen and in four scenes; `festival` (still a synthesised
  placeholder) plays in the Festival Grounds and the ending. Full theme files and
  stems are in `music/`.
- SFX: `bubble`, `click`, `pickup`, `success` (synthesised placeholders).
- Voice: **not recorded yet.** `VOICE_SCRIPT.md` lists all 182 lines by character
  with the filename each clip must have; drop clips in `assets/audio/voice/` and
  run `build_web.py`. `music/NARRATION_SCRIPT.md` has the four opening-narration
  lines with cue times; `compose_theme.py --voice-dir` remixes the theme with them.
  The current narration in `music/` is a synthesized stand-in (Piper, "Ryan").

## 9. Hosting

- The repo is public, so **GitHub Pages** is free: Settings → Pages → Deploy from a
  branch, `main`, `/ (root)`. The game is then at
  `https://fatbaby-eng.github.io/grandpas-games/bakers-undersea-adventure/web/`
  and the root `index.html` is a landing page linking both games. `.nojekyll` is set.
- A private playable copy also exists as a Claude artifact (ask Todd for the link).
- Total web payload is about 5 MB.

## 10. Known rough edges and the backlog

See `BACKLOG.md`. In short:

- Festival loop and all SFX are synthesised placeholders; voice is placeholder.
- Mini-game pieces (net, puzzle shells, arrows, notes), menus and buttons are still
  vector-drawn; everything else is painted.
- `art/baker_poses/` holds 11 extra Baker expressions not yet wired (ending slides,
  reactions).
- Planned side quest: "Baker's Jam Room", a kid-sized music toy (kelp harp, clam
  drums, squeaky sea slug, bubble xylophone, conch bass). Spec in BACKLOG.md.
- A possible HTML overlay for dialogue/menus (crisper text) is noted but not needed.

## 11. Conventions

- Keep both builds passing `python -m pytest`; the content tests are the real
  guard against broken references.
- Never add text to Python or JS when it can live in JSON.
- Keep every new asset on the prompt sheet (`tools/build_prompt_sheet.py`) so the
  style and filenames stay traceable.
- Commit messages describe the change in plain language; the history so far is a
  readable log of how the game was built.
