# Lost Island Drums

A jungle adventure for Baker's Undersea Adventure: big low drums like footsteps, a creeping marimba and a wooden flute on a mysterious island trail. Then everything goes quiet ("what's that?"), the drums build to a crescendo, one beat of silence, a big drum hit, and a chase that tiptoes back to the start. A little spooky but still fun. An original tune and arrangement, made part by part in the Jam Room's Tracks editor with the Jam Room's own instruments. No film music, chant or known melody is used.

## Files
- lost-island-drums.ogg: the one to use in the game. A seamless loop, exactly 80.0 s, 44.1 kHz.
- lost-island-drums.mp3: the same loop for listening (192 kbps). MP3 adds a tiny silence at the start, so loop the OGG in the game.
- lost-island-drums.tracks.json: the multi-track song (13 parts) for the Jam Room's Tracks editor (Session > Open). This version adds a one-bar ending (one last big drum and a D minor chord) so it finishes cleanly when played as a song.
- lost-island-drums-beats.json: the beat grid, with the build, the hits and the drop marked to the 16th.

## The music
- Tempo 96 BPM the whole way, 4/4, straight feel. No tempo changes, so everything can stay on one grid.
- Key: D minor. Chords mostly Dm, Bb, A7 (and Gm).
- Form (32 bars, 2.5 s each):
  - Footsteps, bars 0-7 (0.0 s): the big drum heartbeat, creeping marimba, frogs and rattles. The flute tune starts at bar 4 (10.0 s).
  - Trail, bars 8-15 (20.0 s): the full groove with hand drums, shaker and woodblock. Fireflies (glockenspiel) twinkle at 29.4 s and 39.4 s.
  - Hush, bars 16-17 (40.0 s): the build starts. One deep boom, then almost silence: a ticking woodblock, strange pings, an owl at 43.1 s.
  - Here It Comes, bars 18-21 (45.0 s): the crescendo. Drums on every beat, then 8ths at 47.5 s, 16ths at 50.0 s, a roll at 52.5 s. Strings climb, a whoosh rises. The roll stops dead at 54.375 s: one beat of silence (the gasp).
  - Big Hit, bars 22-23 (55.0 s): six heavy hits with horns, piano and drums together, then five quicker hits stepping down, then a little bongo pickup.
  - Chase, bars 24-29 (60.0 s): the drop. Crash, big drum on every beat, claps on 2 and 4, running woodblocks, the quick marimba riff. A tom fill at 73.75 s.
  - Tiptoe, bars 30-31 (75.0 s): back to the heartbeat, leading straight into bar 0.
- Parts: jungle drums (hand drums, woodblocks, shaker, rattle, crash), big low drums, bass, creeping marimba, wooden flute, low piano, big hit horns, tension strings, jungle mist pad, fireflies (glockenspiel), eerie pings, frogs, whoosh and boom.
- Level: mixed quiet like the other two, about -20.6 LUFS with peaks at -3.5 dB. The build and the hit play about 4 to 6 dB louder than the trail on purpose. The seam was checked and has no click.

## Beat grid (for animating)
- One beat = 0.625 s. One bar = 2.5 s. One 16th = 0.15625 s. The loop is 32 bars = 80.0 s (3,528,000 samples at 44.1 kHz). Beat 1 starts at 0.000 s.
- Heartbeat sections (Footsteps, Trail, Tiptoe): BOOM on beat 1, a softer boom on the "and" of beat 2, BOOM on beat 3. Good for footsteps or a camera bump.
- Build start: 40.0 s (the hush). Crescendo: 45.0 s. Gasp (hold still): 54.375 s to 55.0 s.
- The hit: 55.0 s (crash and a deep boom), then 55.469, 55.938, 56.25, 56.719, 57.188 s.
- Five quick hits: 57.5, 57.813, 58.125, 58.438, 58.75 s. Bongo pickup at 59.375 s.
- The drop (chase starts, crash): 60.0 s.
- In code: t = audio.currentTime % 80; beat = floor(t / 0.625) % 4; bar = floor(t / 2.5) % 32. The beat grid's bigHits and quickHits lists hold the exact hit times; its sections list says which part you are in.

## Putting it in the game
The game plays its music looped at volume 0.5 and looks for .ogg first. To use this one, put lost-island-drums.ogg in assets/audio (for example as assets/audio/lost_island_drums.ogg), point a scene's "music" at "lost_island_drums", and rebuild with python tools/build_web.py. If Grok Build handles it, tell it: add lost_island_drums.ogg as a looping track next to Sea Turtle Shuffle and Luau Torch Party, volume about 0.5, and use lost-island-drums-beats.json for the build (40.0 s), the hits (55.0 s to 58.75 s) and the drop (60.0 s).

## Sounds and credits
The marimba, flute (recorder), piano, bass, glockenspiel and hand drums are the Jam Room's public-domain (CC0) samples (FreePats and the Versilian Community Sample Library). The big low drums, horns, strings, mist pad, pings, frogs, whoosh and boom are the Jam Room's own synths.

Made 2026-12-10 by rendering the Tracks song offline with the Jam Room's engine. how-it-was-made/ has the builder (build.py), the loop folder (fold.py), the renderer (render-song.cjs) and the song list entry.
