# Music for Baker's Undersea Adventure

Three original background loops, made for this game. Nothing here is wired into
the game yet: the game still plays `../underwater.ogg`. Pick where each one plays.

| Song | Feel | Tempo | Loop length | Good for |
|---|---|---|---|---|
| `sea-turtle-shuffle` | soft ukulele shuffle, F major | 92 BPM, 4/4 shuffle | 48 bars, 125.217 s | everyday reef music; the dancing sea turtles |
| `luau-torch-party` | hula sway that builds to a log-drum fire dance, C major / A minor | 100 BPM, 4/4 | 30 bars, 72.0 s | the festival grounds, a luau or dance scene |
| `lost-island-drums` | mysterious jungle trail, a hush, a big drum hit, a chase, D minor | 96 BPM, 4/4 | 32 bars, 80.0 s | the dark cave, the sunken ship, an adventure or chase moment |

Each song has four files:

- `NAME.ogg`: use this one in the game. It loops seamlessly (44.1 kHz).
- `NAME.mp3`: the same loop for listening. MP3 adds a tiny silence at the start, so loop the OGG.
- `NAME-notes.md`: chords, form, parts, levels and the beat grid in words.
- `NAME-beats.json`: the beat grid as data, for animating dancers in time.

All three are mixed quiet on purpose (about -20 LUFS, peaks near -3.5 dB),
roughly 7 dB softer than the current `underwater.ogg`.

The notes mention a `.tracks.json` multi-track file; those editor files are not
included here.

To try one as the main music: copy its `.ogg` over `../underwater.ogg` (the game
looks for `assets/audio/underwater.ogg`, then `.mp3`, then `.wav`), then run
`python tools/build_web.py` so `web/` picks it up.
