#!/usr/bin/env python3
"""LOCK-3: Best AI Video Formula for Animation - Lock Character, Sound & Quality.

Builds the entry text for make.fun competition
u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.

The entry is ONE text (1-1000 chars, UTF-8) written to /output/entry.txt:
a compact, repeatable formula another creator can rerun tomorrow and get
the same character, the same sound and the same look in every scene.

The formula is assembled from locked data (character sheet, seed, sound
plan, quality plan, scene list) so every scene prompt is built from the
same blocks - nothing is typed twice, nothing drifts between scenes.

Usage:
    python3 main.py                # writes /output/entry.txt (or ./output/)
    python3 main.py --check        # validate only, print char count + VALID
    python3 main.py --out <path>   # write to a chosen path
"""

import argparse
import os
import sys

# ---------------------------------------------------------------- locks ---
# Every value below is a LOCK: it appears verbatim in every scene prompt.
SEED = 421337
CHAR_NAME = "Milo"
CHAR_SHEET = (
    "Milo, small orange tabby, big green eyes, blue knitted scarf, "
    "white chest"
)
CHAR_REF = "milo_ref.png (front/side/back)"
NEGATIVE = "extra limbs,blur,text"
STYLE = "Pixar 3D, soft warm light"
ASPECT = "9:16 1080x1920"
FPS = 24
VOICE = "ElevenLabs Milo-Warm, stability .45"
SFX = "rain loop -18dB"
MUSIC = "piano 72BPM C-major, same 8-bar loop"
MIX = "-14 LUFS"
TOOLS = "Midjourney>Kling 2.1 img2video>ElevenLabs>CapCut"
MOTION = "slow push-in only, 4s clips, no in-scene cuts"

TEMPLATE = "[CHAR]+[ACTION]+[SETTING]+[LIGHT]+[CAMERA]|style|seed 421337|NEG: extra limbs,blur,text"

FLOW = "1 sheet+ref 2 prompt scenes 3 render seed-locked 4 voice+SFX+music 5 continuity check"

# ------------------------------------------------------- example scenes ---
# The competition's published story, applied scene by scene.
SCENES = [
    ("S1", "Milo walks alone, gentle rain, lantern unlit, grey light"),
    ("S2", "lantern glows warm gold, rain turns to sparkles"),
    ("S3", "Milo shares the light with friends under one big umbrella"),
]

MAX_CHARS = 1000


def render_entry() -> str:
    """Assemble the entry text from the locked blocks. Deterministic."""
    parts = [
        "LOCK-3 \u2014 Milo & the Rain Lantern.",
        "TEMPLATE: " + TEMPLATE + ".",
        "CHAR LOCK: " + CHAR_SHEET + "; ref " + CHAR_REF
        + " per clip; seed 421337 fixed; same CHAR block verbatim.",
        "SOUND LOCK: 1 voice/character: Milo warm meow (" + VOICE
        + "); " + SFX + "; " + MUSIC + "; mix " + MIX + ".",
        "QUALITY LOCK: " + ASPECT + ", " + str(FPS) + "fps, " + STYLE
        + "; " + MOTION + ".",
        "TOOLS: " + TOOLS + ". FLOW: " + FLOW + ".",
        " ".join(
            "%s: %s." % (tag, text) for tag, text in SCENES
        ),
        "CARRY-OVER: last frame = next first frame + ref; "
        "same seed/NEG/CHAR \u2014 rerun tomorrow, same Milo.",
    ]
    return " ".join(parts)


def validate(text: str) -> tuple:
    """The sealed gate: UTF-8 text of 1 to 1000 chars, not only whitespace."""
    if not isinstance(text, str):
        return False, "not text"
    if not text.strip():
        return False, "only whitespace"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False, "not UTF-8"
    if len(text) < 1 or len(text) > MAX_CHARS:
        return False, "length %d outside 1-%d" % (len(text), MAX_CHARS)
    return True, "ok"


def audit_locks(text: str) -> list:
    """Every lock must be present verbatim in the rendered entry text."""
    required = [
        ("template", TEMPLATE),
        ("char sheet", CHAR_SHEET),
        ("seed", "seed 421337"),
        ("negative", "NEG: " + NEGATIVE),
        ("voice", VOICE),
        ("music", MUSIC),
        ("quality", ASPECT),
        ("style", STYLE),
        ("tools", TOOLS),
        ("flow", FLOW),
    ]
    missing = [name for name, token in required if token not in text]
    for tag, scene in SCENES:
        if ("%s: %s." % (tag, scene)) not in text:
            missing.append("scene " + tag)
    return missing


def write_entry(path: str) -> str:
    text = render_entry()
    valid, reason = validate(text)
    if not valid:
        raise SystemExit("INVALID entry: %s" % reason)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return text


def default_out() -> str:
    try:
        os.makedirs("/output", exist_ok=True)
        probe = "/output/.write-test"
        with open(probe, "w") as fh:
            fh.write("ok")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        return os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "output", "entry.txt")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true",
                        help="validate the entry text without writing it")
    parser.add_argument("--out", default=None,
                        help="output path (default: /output/entry.txt)")
    args = parser.parse_args(argv)

    text = render_entry()
    valid, reason = validate(text)
    print("chars=%d valid=%d (%s)" % (len(text), 1 if valid else 0, reason))
    if not valid:
        return 1
    missing = audit_locks(text)
    if missing:
        print("locks missing from entry text: %s" % ", ".join(missing))
        return 1
    print("locks present: template, char, seed, negative, voice, music, "
          "quality, style, tools, flow, scenes S1-S3")
    if args.check:
        print(text)
        return 0
    path = args.out or default_out()
    write_entry(path)
    print("wrote %s (%d chars)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
