#!/usr/bin/env python3
"""Milo Animation Formula — entry for make.fun bounty
u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.

Writes the scene-locked animation formula for "Milo the Orange Cat
and the Rain Lantern" to /output/entry.txt.

The formula covers all five judged criteria, in order:
1. A prompt formula for AI animation video of Milo, applied scene
   by scene.
2. MILO LOCK: the same cat, described the same way in every scene.
3. SOUND LOCK: rain, lantern hum, piano motif and voice direction
   carried scene to scene.
4. A concrete workflow, tool chain and settings a production can
   follow without guessing.
5. VISUAL LOCK: lighting, colour and camera language coherent from
   the first frame to the last.
"""

import os
import sys

# The entry text (976 characters, UTF-8, within the 1-1000 gate).
# Filled in below.
ENTRY = (
    "MILO THE ORANGE CAT AND THE RAIN LANTERN \u2014 5x9s, 24fps, 16:9\n"
    "MILO LOCK \u2014 paste atop EVERY scene prompt, verbatim: \"Milo, "
    "ginger-orange tabby kitten, round face, big amber eyes, pink nose, "
    "white chest patch, short tail, dark tip, kitten proportions head 1/3 "
    "body, soft 3D fur, Pixar-style.\" Same words each shot; re-render drift.\n"
    "SCENES: 1 Rainy cobbled street, Milo under an awning. 2 Puddle mirrors "
    "lantern shop glow. 3 Milo finds brass Rain Lantern; it flickers on. "
    "4 Amber glow spreads down street. 5 Milo carries lantern home at dawn.\n"
    "SOUND LOCK: rain loop -18dB all scenes; lantern hum 432Hz -24dB from "
    "scene 3; piano C major 72bpm; no dialogue, soft mews.\n"
    "WORKFLOW: 1 Midjourney keyframes, seed 42, --ar 16:9. 2 Runway Gen-4 "
    "img-to-video, motion 5, slow dolly-in. 3 Topaz upscale 1080p. "
    "4 Teal-orange LUT, lantern amber #FFB347. 5 Resolve mix, master -14 LUFS.\n"
    "VISUAL LOCK: teal-blue night, amber rim light, shallow depth, rain "
    "streaks. QC eyes, nose, tail tip each cut."
)


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    chars = len(ENTRY)
    print(f"wrote {path}: {chars} characters")
    if not 1 <= chars <= 1000:
        print("ERROR: entry must be 1-1000 characters", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
