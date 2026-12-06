#!/usr/bin/env python3
"""Best AI Video Formula for Animation -- Lock Character, Sound & Quality.

Writes the compact, repeatable formula to /output/entry.txt.
Stdlib only, deterministic. Gate: 1-1000 UTF-8 chars, not whitespace-only.
"""
import os

FORMULA = (
    "FORMULA: LOCK CHARACTER, SOUND, QUALITY.\n"
    "TEMPLATE: \"[CHAR], [ACTION], [SETTING], Pixar 3D, warm light, 9:16, 24fps, seed 42.\"\n"
    "CHARACTER: Milo=small orange tabby, big green eyes, blue knitted scarf. "
    "Verbatim in every prompt; seed 42; hero first (Midjourney --seed 42), "
    "image-ref every scene (Runway Gen-4).\n"
    "WORKFLOW: 1 sheet+hero 2 lock seed+ref 3 prompt scene 4 generate "
    "5 check vs sheet 6 regen on drift 7 CapCut 8 export.\n"
    "SOUND: Milo=ElevenLabs 'Warm Cat' only. Rain -18dB. "
    "Piano 70bpm, same track, duck -12dB under meow.\n"
    "QUALITY: 1080x1920, 9:16, 24fps, Pixar-style 3D, soft warm light, "
    "slow pan/dolly, cam 0.3, 5s clips, Topaz upscale.\n"
    "S1: Milo walks alone in gentle rain, lantern unlit; rain+piano; slow dolly-in.\n"
    "S2: Lantern glows warm gold, rain turns to sparkles; Milo meows; piano swells.\n"
    "S3: Milo shares light with friends under one umbrella; warm light; voices distinct.\n"
    "CARRY-OVER: next scene starts from last frame + same sheet, seed, ref, "
    "voice, music; re-check sheet."
)

OUT = "/output/entry.txt"


def main():
    text = FORMULA.strip()
    assert text, "formula must not be empty"
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 1000, f"char count {len(text)} out of gate range"
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    print(f"wrote {OUT}: {len(text)} chars, {len(encoded)} bytes")


if __name__ == "__main__":
    main()
