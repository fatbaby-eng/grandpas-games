# Peek-a-Boo: what's left to record

As of December 2, 2026 the voice is complete: all 138 lines are recorded, verified, and built into the game. What follows is optional.

## Voice lines (13)

| # | Line to read | Save as |
|---|---|---|
| 1 | Where did Frecord take over. Same folder, same build.

| Make this | Save as |
|---|---|
| Quack! Quack! | `sfx_duck` |
| Oink, oink! | `sfx_pig` |
| Hoo, hoo! (low and soft) | `sfx_owl` |
| Neigh! (a whinny) | `sfx_horse` |
| Baa-aa! | `sfx_sheep` |
| Putt-putt-putt (an engine, about a second) | `sfx_tractor` |
| Choo-choo! Woo-woo! (the whistle) | `sfx_train` |
| Wee-oo, wee-oo! (a siren, two swoops) | `sfx_firetruck` |
| Rawr! (big but friendly) | `sfx_dino` |
| Ding! (a happy note; a toy xylophone works) | `sfx_chime` |
| Yaaay! and a clap, about two seconds | `sfx_celebration` |
| Hmm, not there. (a soft two-note hum) | `sfx_empty` |
| Psst! (quiet) | `sfx_nudge` |
| Tick. (a tongue click, very short) | `sfx_flip` |
| Ding. (one short note; the game repeats it per number) | `sfx_count` |
| A gentle hum or lullaby, 20 to 40 seconds, that can repeat | `music_loop` |

## Then

```
node tools/voice-build.js recordings/clips index.html
```

For a single long take, run `tools/transcribe.py`, `tools/pick-takes.py`, and `tools/verify-clips.py` first (see README), or send me the take and I'll do it.
