# mood-audio

Instrumental music for [mood](https://github.com/0xBreadguy/mood), the Omarchy music plugin.
The [collection index](collection.json) describes 19 recordings across seven moods. Audio stays out of Git.

## First collection

| Mood | Tracks |
| --- | --- |
| Deep Focus | Amber Grain, Bookcloth, Under Glass, Late Sun, Margin Notes |
| Terminal | Idle Line, Half Duplex, Night Shift, Soft Clock, Side Channel |
| Orbit | Parallax, Night Side, Ice Halo, Far Tide, Gravity Assist |
| Chillhop | Window Seat |
| Zen | Reed Garden |
| Hybrid | Tidal Map |
| Jazz Lounge | Corner Table |

These recordings were generated locally from text with [ACE-Step 1.5 Turbo](https://github.com/ACE-Music/ACE-Step-1.5).
No reference recordings were supplied. The masters retain the arrangements and use fixed gain, short fades and occasional edits to close long gaps.

## Verify the collection

Run `python3 verify.py` to check the index. With the MP3s in one directory, run
`python3 verify.py /path/to/mp3s` to check the file list, byte counts, SHA-256 digests and CRC-32 values against the index.

Each track has a stable ID and a category key for the plugin. The index describes the files only. It grants no rights to the recordings and does not enable playback in the plugin.
