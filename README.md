# mood-audio

Instrumental music and nature sound for [mood](https://github.com/0xBreadguy/mood), the Omarchy music plugin. It's 26 tracks across ten moods, all released under CC0, so you can use them anywhere without asking.

Download single files from the [v0.2.0 release](https://github.com/0xBreadguy/mood-audio/releases/tag/v0.2.0), or open the [streaming playlist](https://github.com/0xBreadguy/mood-audio/releases/download/v0.2.0/mood.m3u8) in a music player.

## What's in v0.2.0

| Mood | Tracks |
| --- | --- |
| Deep Focus | Paper Light, Quiet Desk, Warm Index, Still Hour |
| Terminal | Cold Socket, Loopback Glow, Clean Pipe, Zero Drift |
| Orbit | Lagrange Point, Solar Veil, Perihelion, Quiet Apogee |
| Synthwave | Chrome Avenue, Night Overpass |
| Chillstep | Velvet Horizon, Glass Current |
| Chillhop | Rainy Corner |
| Zen | Cedar Courtyard |
| Hybrid | Cedar and Wire |
| Jazz Lounge | Blue Booth |
| Nature | Soft Rain on Leaves, Mountain Brook, Daytime Pine Forest, Night Meadow, Distant Ocean Surf, Crackling Hearth |

This release replaces the v0.1.0 drafts. Those files are still on [their release page](https://github.com/0xBreadguy/mood-audio/releases/tag/v0.1.0), so anything pinned to that version keeps working.

## How the tracks were made

All 26 tracks are AI-generated from text descriptions, with no reference recordings supplied. The 20 music tracks come from Google Lyria 4, and the six nature tracks come from OpenAI Sound. The nature tracks imitate field recordings; nobody took a microphone into the woods.

Each one was exported as a 48 kHz stereo WAV, then trimmed, faded at both ends and leveled so you don't have to reach for the volume between tracks. A few were cut shorter to drop a section that didn't fit the mood:

| | Format | Loudness target |
| --- | --- | --- |
| Music | MP3, 256 kbps constant bitrate | -16 LUFS |
| Nature | Ogg Vorbis, quality 6 | -18 LUFS |

LUFS measures how loud something sounds over its whole length. Nature sits a little lower because it's meant to stay in the background. The MP3s use a constant bitrate so mood can resume partway through a track by jumping straight to the right byte.

## Use the index

[collection.json](collection.json) lists every file with its mood, title, length, size, SHA-256 and CRC-32, plus the generator that made it. `gainDb` is the small correction a player should apply to reach the loudness target, and it's `0.0` when a track is already there.

To check the index:

```sh
python3 verify.py
```

To check downloaded audio against it, point the script at a folder with all 26 files:

```sh
python3 verify.py /path/to/audio
```

## Recording rights

To the extent possible under law, 0xBreadguy waives all copyright and related or neighboring rights they hold in the 26 recordings listed in this collection under [CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). This dedication applies to the recordings only.
