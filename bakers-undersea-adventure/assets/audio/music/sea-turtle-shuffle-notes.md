# Sea Turtle Shuffle

Background music for Baker's Undersea Adventure: a soft, plucky ukulele shuffle that loops forever under the game. An original tune and arrangement, made part by part in the Jam Room's Tracks editor with the Jam Room's own instruments.

## Files
- sea-turtle-shuffle.ogg: the one to use in the game. A seamless loop, 2:05.2, 44.1 kHz stereo.
- sea-turtle-shuffle.mp3: the same loop for listening (192 kbps). MP3 files add a tiny silence at the start, so for looping in the game use the OGG.
- sea-turtle-shuffle.tracks.json: the multi-track song (10 parts) for the Jam Room's Tracks editor. This version has a one-bar ending so it finishes on an F chord when played as a song.
- sea-turtle-shuffle-beats.json: the beat grid for animating the dancing sea turtles.

## The music
- Tempo 92 BPM, 4/4, shuffle feel (the off-beat lands on the last third of each beat). Key of F major.
- Chords: verses go F, Bb, F, D7, G7, C7, F, C7 (the D7, G7, C7, F turnaround is the classic island "vamp"). The bridges go Dm, Am, Bb, F, Bb, C7, Am7 to D7, G7 to C7.
- Form, 8 bars each: Verse, Verse 2, Bridge, Verse 3, Bridge 2, Verse 4. Verse 4 ends on C7, which leads straight back into the first verse, so the loop never sounds like it stops.
- Parts: shuffle beat (soft kick, rim click, shaker), bass, ukulele strum, ukulele tune, guitar picking, marimba, vibraphone, glockenspiel, ocean pad and bubbles.
- Level: mixed quiet on purpose, about -20 LUFS with peaks at -3.7 dB, roughly 7 dB softer than the old underwater.ogg. The game also plays music at half volume, and M or the Sound button mutes it.

## Beat grid (for the dancing turtles)
- One beat = 0.652174 s. One bar = 2.608696 s. The loop is exactly 48 bars = 125.217 s (5,522,087 samples at 44.1 kHz).
- Beat 1 starts at 0.000 s. Soft kick on beats 1 and 3, rim click on beats 2 and 4, shaker on every shuffle 8th.
- Sections: Verse 0.0 s, Verse 2 20.9 s, Bridge 41.7 s, Verse 3 62.6 s, Bridge 2 83.5 s, Verse 4 104.3 s.
- In code: beat = floor(audio.currentTime / 0.652174) % 4, bar = floor(audio.currentTime / 2.608696) % 48. Step on 1 and 3, sway on 2 and 4.

## Putting it in the game
The game (grandpas-games repo, bakers-undersea-adventure) plays the music named "underwater" from assets/audio/underwater.ogg, looped, at volume 0.5 (web/js/audio.js). It looks for .ogg first, then .mp3, then .wav.
1. Copy sea-turtle-shuffle.ogg over assets/audio/underwater.ogg (keep the old one as underwater-old.ogg if you like).
2. Run python tools/build_web.py so it is copied into web/assets/audio too (or copy it over web/assets/audio/underwater.ogg by hand).
3. To give it its own name instead, put it in as assets/audio/sea_turtle_shuffle.ogg and change "music": "underwater" (and "title_music") to "sea_turtle_shuffle" in the scene and quest data, then rebuild.
If Grok Build has changed how the game loads music in your local copy, tell it: replace the background loop with sea-turtle-shuffle.ogg, loop it, keep the volume at about 0.5.

## Sounds and credits
The ukulele, guitar, bass, marimba, vibraphone, glockenspiel and kit are the Jam Room's public-domain (CC0) samples (FreePats and the Versilian Community Sample Library). The ocean pad and bubbles are the Jam Room's own synths.

Made 2026-12-10 by rendering the Tracks song offline with the Jam Room's engine. how-it-was-made/ has the builder (build.py) and the loop folder (fold.py).
