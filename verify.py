"""Check the collection index and optionally its local MP3 and Ogg assets."""

import argparse
import hashlib
import json
import re
import zlib
from collections import Counter
from pathlib import Path

FORMATS = ("mp3", "ogg")
GENERATORS = ("lyria-4", "openai-sound")


def verify(index, audio=None):
    if index["version"] != 1:
        raise ValueError("Unsupported collection format")
    if (index.get("license") != "CC0-1.0"
            or index.get("licenseUrl") != "https://creativecommons.org/publicdomain/zero/1.0/"):
        raise ValueError("The collection must specify CC0 1.0 for its recordings")
    categories = index["categories"]
    if not categories or not index["tracks"]:
        raise ValueError("Empty collection")
    for key, name in categories.items():
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,40}", key) or not 1 <= len(name.strip()) <= 24:
            raise ValueError(f"Invalid category {key!r}")

    counts = Counter()
    files = set()
    slugs = set()
    hashes = set()
    for t in index["tracks"]:
        name = t["file"]
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*\.(?:" + "|".join(FORMATS) + ")", name):
            raise ValueError(f"Invalid filename {name!r}")
        slug, extension = name.rsplit(".", 1)
        if t.get("format", "mp3") != extension:
            raise ValueError(f"Format does not match extension for {name}")
        if slug in slugs or t["sha256"] in hashes:
            raise ValueError(f"Duplicate track {name}")
        if t["id"] != "mood-audio:" + slug or not t["title"].strip():
            raise ValueError(f"Missing title or inconsistent ID for {name}")
        if t["category"] not in categories:
            raise ValueError(f"Unknown category for {name}")
        if not (0 < t["size"] <= 64 * 1024 * 1024 and 0 < t["seconds"] < 3600):
            raise ValueError(f"Invalid size or duration for {name}")
        if not re.fullmatch("[a-f0-9]{64}", t["sha256"]) or not re.fullmatch("[a-f0-9]{8}", t["crc32"]):
            raise ValueError(f"Invalid checksum for {name}")
        gain = t.get("gainDb", 0)
        if isinstance(gain, bool) or not isinstance(gain, (int, float)) or not -18 <= gain <= 12:
            raise ValueError(f"Invalid gain for {name}")
        if "generator" in t and t["generator"] not in GENERATORS:
            raise ValueError(f"Unknown generator for {name}")
        if audio is not None:
            data = (audio / name).read_bytes()
            if (len(data) != t["size"] or hashlib.sha256(data).hexdigest() != t["sha256"]
                    or f"{zlib.crc32(data):08x}" != t["crc32"]):
                raise ValueError(f"Asset differs from index: {name}")
        files.add(name)
        slugs.add(slug)
        hashes.add(t["sha256"])
        counts[t["category"]] += 1
    if set(counts) != set(categories):
        raise ValueError("Unused categories")
    if audio is not None and files != {p.name for p in audio.iterdir() if p.suffix[1:] in FORMATS}:
        raise ValueError("Unexpected audio files in collection folder")
    return counts


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("audio", type=Path, nargs="?", help="Folder of MP3 and Ogg files to verify")
    args = parser.parse_args()
    index = json.loads(Path(__file__).with_name("collection.json").read_text(encoding="utf-8"))
    counts = verify(index, args.audio)
    scope = "Index and files" if args.audio else "Index only"
    print(f"{scope} verified for {sum(counts.values())} tracks in {len(counts)} categories")
