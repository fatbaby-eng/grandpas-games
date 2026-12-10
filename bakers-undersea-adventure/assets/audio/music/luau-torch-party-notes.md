# Luau Torch Party

A luau for Baker's Undersea Adventure: a gentle hula sway on ukulele and slack-key guitar that builds into a fire dance on log drums, then cools back down and starts again. A companion to Sea Turtle Shuffle for the game's music room. An original tune and arrangement, made part by part in the Jam Room's Tracks editor with the Jam Room's own instruments. No traditional chant, mele or known melody is used.

## Files
- luau-torch-party.ogg: the one to use in the game. A seamless loop, exactly 72.0 s, 44.1 kHz.
- luau-torch-party.mp3: the same loop for listening (192 kbps). MP3 adds a tiny silence at the start, so loop the OGG in the game.
- luau-torch-party.tracks.json: the multi-track song (12 parts) for the Jam Room's Tracks editor (Session > Open). This version adds a one-bar ending on a C chord so it finishes cleanly when played as a song.
- luau-torch-party-beats.json: the beat grid for animating the dancers.

## The music
- Tempo 100 BPM the whole way, 4/4, straight feel. No tempo changes: only the feel changes, so the dancers can stay on one grid.
- Key: C major for the hula, A minor for the fire dance.
- Form (30 bars, 2.4 s each):
  - Hula, bars 0-7 (0.0 s): C C F C D7 G7 C G7. Ukulele tune, slack-key guitar, island strum, gourd drum and rattle.
  - Hula 2, bars 8-15 (19.2 s): same chords, the last bar turns to E7. Vibraphone doubles the tune and a soft steel-guitar swell floats on top.
  - Torches, bars 16-19 (38.4 s): Am F G E7. A kick on every beat, congas fill in bar by bar, a soft whoosh rises, log drums wake up in bar 19.
  - Fire Dance, bars 20-27 (48.0 s): Am Am F G Am Am Dm E7. Log drums in running 16ths, claps on 2 and 4, a quick marimba riff (glockenspiel joins in the second half). Bar 27 is a drum roll.
  - Cool Down, bars 28-29 (67.2 s): F G7, soft, leading back into the hula.
- Parts: ipu and log drums (kit), bass, ukulele strum, ukulele tune, slack-key guitar, marimba, vibraphone, glockenspiel, steel swell, warm pad, bubbles, torch whoosh.
- Level: mixed quiet like Sea Turtle Shuffle, about -20.7 LUFS with peaks at -3.6 dB. The fire dance plays about 3 dB louder than the hula on purpose. The seam was checked and has no click.

## Beat grid (for the dancers)
- One beat = 0.6 s. One bar = 2.4 s. One 16th = 0.15 s. The loop is 30 bars = 72.0 s (3,175,200 samples at 44.1 kHz). Beat 1 starts at 0.000 s.
- Hula and Hula 2 (0.0 s to 38.4 s) and Cool Down (67.2 s to 72.0 s): half-time sway. Deep drum on beats 1 and 3: sway left on 1, right on 3, hands wave on every beat.
- Torches (38.4 s to 48.0 s): kick on every beat, getting stronger. Good for lighting the torches one by one.
- Fire Dance (48.0 s to 67.2 s): double-time feel. Kick on every beat, claps on 2 and 4, log drums on every 16th. The cymbal at 48.0 s is the torches flaring. Bar 27 (64.8 s to 67.2 s) is a drum roll: a good spot for a torch spin.
- In code: t = audio.currentTime % 72; beat = floor(t / 0.6) % 4; bar = floor(t / 2.4) % 30. Look up the section from the sections list in the beat grid.

## Putting it in the game
The game plays its music looped at volume 0.5 and looks for .ogg first. To use this one in the music room, put luau-torch-party.ogg in assets/audio (for example as assets/audio/luau_torch_party.ogg), point the music room's track list or scene "music" at "luau_torch_party", and rebuild with python tools/build_web.py. If Grok Build handles the music room, tell it: add luau_torch_party.ogg as a second looping track next to Sea Turtle Shuffle, volume about 0.5, and sync the dancers to luau-torch-party-beats.json.

## Sounds and credits
The ukulele, guitar, bass, marimba, vibraphone, glockenspiel and drums are the Jam Room's public-domain (CC0) samples (FreePats and the Versilian Community Sample Library). The steel swell, pad, bubbles and whoosh are the Jam Room's own synths.

Made 2026-12-10 by rendering the Tracks song offline with the Jam Room's engine. how-it-was-made/ has the builder (build.py) and the loop folder (fold.py).
