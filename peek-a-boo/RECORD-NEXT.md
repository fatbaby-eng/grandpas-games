# Peek-a-Boo: what's left to record

As of December 2, 2026: 138 of 234 voice lines are recorded. The remaining 96 are the **Feedback** tier, the lines the game used to make up on the spot in the phone's voice. `RECORD-NEXT-lines.txt` has them bare, one per line with a break, in this order. One long take is fine; group reads work (all nine "Peek-a-boo" lines in a row, then all nine "There you are", and so on).

## Feedback (96)

Nine friends each (Duck, Piggy, Owl, Horse, Sheep, Tractor, Train, Firetruck, Dino):

- Peek-a-boo, ___!  (every reveal in Discovery and Explorer)
- There you are, ___!  (found him)
- Hi ___!  (Say hi)
- That's ___!  (a wrong tap; friendly, never a buzzer)
- Where's ___?  (follows "That's Duck!")
- ___ is different!
- ___ comes next!

Six colors each (red, blue, green, yellow, purple, pink):

- Red!  (the color, spotted)
- That's the red one.

Plus "That's Baker!" for the letters level.

Nine fixed: Not there! · Listen again! · That's it! · Look at the shape! · That's the big one. · That's the little one. · Let's count! · Hmm, look again. · Three clean rounds in a row!

Eight cheers: Way to go, Baker! · Baker found them all! · Grandpa's so proud! · You did it, Baker! · Amazing, Baker! · Baker counted them all! · What a counter, Baker! · Baker said hi to everyone!

Three dress-up giggles: Baker looks so silly! · Looking fancy, Baker! · So cute, Baker!

## Sounds and music (optional, 16)

Quack, oink, hoot, neigh, baa, engine, whistle, siren, roar, the chime, the cheer, the empty-spot hum, the psst, the flip tick, the count ding, and a music loop. File names and notes are the last tier of `voice-script.html`.

## Then

```
node tools/voice-build.js recordings/clips index.html
```

For a long take: `tools/transcribe.py`, `tools/pick-takes.py`, `tools/verify-clips.py` (see README), or send me the take.
