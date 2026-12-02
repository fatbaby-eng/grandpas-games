# Peek-a-Boo: what's left to record

As of December 2, 2026. 125 of 138 voice lines are done. These 13 remain. Read them in this order with a short pause between lines; one long take is fine. Save the take (or the clips) anywhere under `recordings/raw/`.

## Voice lines (13)

| # | Line to read | Save as |
|---|---|---|
| 1 | Where did Firetruck go? *(this one got cut off at the end of the November take)* | `where_did_firetruck_go` |
| 2 | Find the red gift! | `find_the_red_gift` |
| 3 | Find the blue gift! | `find_the_blue_gift` |
| 4 | Dino! *(like you just spotted him)* | `dino` |
| 5 | Find Dino! | `find_dino` |
| 6 | Watch Dino hide! *(a stage whisper)* | `watch_dino_hide` |
| 7 | Where did Dino go? *(real peek-a-boo voice)* | `where_did_dino_go` |
| 8 | Tap the big Dino! *(big voice)* | `tap_the_big_dino` |
| 9 | Tap the little Dino! *(little voice)* | `tap_the_little_dino` |
| 10 | Two dinos! A pair! | `two_dinos_a_pair` |
| 11 | Dino goes in the barn! | `dino_goes_in_the_barn` |
| 12 | D is for Dino. Find Dino! *(say the letter, then the name)* | `d_is_for_dino_find_dino` |
| 13 | D is for Dino! | `d_is_for_dino` |

## Sounds and music (optional, 16)

The game makes these with beeps today. Any you record take over. Same folder, same build.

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
