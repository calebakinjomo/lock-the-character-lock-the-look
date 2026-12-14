#!/usr/bin/env python3
"""Lock the Character, Lock the Look.

Writes one reusable AI video formula to /output/entry.txt. The formula keeps
one original animated character ("Zola", a teen cartographer) recognizable
across every shot, with one consistent voice, clean sound and a polished
finish. Self-contained: no network, no secrets, no dependencies.
"""

import os
import tempfile

ENTRY = (
    '1 REF SHEET: "Zola" front+3/4+back, 3 expressions, 3 poses; anchors: '
    "round face, freckles, dark curly topknot, amber goggles on forehead, "
    "teal coat, brass compass, palette teal/amber/cream, 1:5 head-body. "
    "2 LOCK: seed 4242 fixed; ref image in EVERY shot; LoRA/adapter 0.7. "
    '3 TEMPLATE: "[CHAR] [ACTION], [CAMERA], [LIGHT], [STYLE]. Neg: extra '
    'limbs, changed face, new outfit, blur." e.g. Zola unfolds map, medium '
    "shot, golden hour, 2D storybook. 4 CONTINUITY: wardrobe/props/bg frozen "
    "per scene; match-cut on action; last frame=next first frame. 5 VOICE: "
    "one profile (warm, mid-pitch, 150wpm, same accent); \u226412 words/line; "
    "record dialogue first; lip-sync pass per line. 6 SOUND: ambience -18dB; "
    "music duck -6dB under dialogue; SFX exactly on action beats. 7 QC: "
    "upscale 2x, interpolate 24fps, deflicker, drift-check vs ref sheet, "
    "export 1080p24 H.264. 8 FIX: drift=reseed+ref; voice shift=re-record; "
    "flicker=deflicker+rerender."
)


def main() -> None:
    # Gate self-check: the entry must be 1-1000 UTF-8 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 1000, "entry length out of gate"
    assert ENTRY.strip(), "entry is only whitespace"
    data = ENTRY.encode("utf-8")  # fails loudly if the entry ever stops being UTF-8
    os.makedirs("/output", exist_ok=True)
    entry = "/output/entry.txt"
    # Atomic write: a crash mid-write must never leave a partial entry.txt.
    fd, tmp = tempfile.mkstemp(dir="/output", prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        # mkstemp leaves mode 0600 and the grader reads as another user
        # (uid 65534), so set world-readable before the replace.
        os.chmod(tmp, 0o644)
        os.replace(tmp, entry)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
