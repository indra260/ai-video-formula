#!/usr/bin/env python3
"""Best AI Video Formula for Animation — Lock Character, Sound & Quality.

Writes the winning formula (duel winner: Kling 2.1 + ElevenLabs + CapCut,
template-first, all three locks pinned to fixed numbers) to /output/entry.txt.
Deterministic, Python 3 stdlib only, no network, no randomness.
"""

import os

FORMULA = (
    "LOCK-3 FORMULA: Milo the Orange Cat and the Rain Lantern\n"
    "TEMPLATE: [CHAR] Milo, small orange tabby, big green eyes, blue knitted "
    "scarf. [STYLE] Pixar-style 3D, warm light, 9:16, 720x1280, 24fps. "
    "[SCENE] <action>. [MOTION] push-in.\n"
    "WORKFLOW: 1. Sheet: 4-angle Milo turntable, seed 424242. "
    "2. Lock best frame as ref. 3. Prompt each scene from TEMPLATE. "
    "4. Gen 5s clips, Kling 2.1, motion 4/10, CFG 7. "
    "5. Voice: ElevenLabs 'Warm Cat', seed 77. 6. Mix: rain -18dB, "
    "piano 72 BPM C major, meow -12dB. 7. Edit: CapCut, 24fps, "
    "8-frame crossfades.\n"
    "LOCKS: Character: sheet+seed 424242+ref, every scene. "
    "Sound: one voice/char, same SFX pack, same piano loop. "
    "Quality: same style tokens, 720x1280, 24fps, no mid-run upscale.\n"
    "SCENES: 1 Milo walks in gentle rain, lantern unlit, 5s. "
    "2 Lantern glows warm gold, rain turns to sparkles, 5s. "
    "3 Milo shares light with friends under one big umbrella, 5s.\n"
    "CARRY-OVER: last frame of scene N = first frame of N+1; same seed, "
    "ref, voice; re-check sheet before each render."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA)
    print(f"wrote /output/entry.txt ({len(FORMULA)} chars)")


if __name__ == "__main__":
    main()
