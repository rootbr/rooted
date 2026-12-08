"""A silent audio file for the tests of a built page: the page's audio element reads a real file behind --voice."""
from __future__ import annotations

import wave
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any

RATE = 8000        # frames a second, one byte each: a second of silence is 8 kB
SILENT = b"\x80"   # the middle of the unsigned 8-bit range, the sample of no sound
AFTER = 0.5        # seconds of audio after the last cue's end


def write_silence(path: Path, seconds: float) -> None:
    """Writes a WAV of `seconds` of silence, one channel, 8-bit, 8000 Hz; `seconds` is above 0."""
    if not seconds > 0:
        raise ValueError(f"a silent audio lasts longer than 0 seconds, not {seconds!r}")
    with wave.open(str(path), "wb") as audio:
        audio.setnchannels(1)
        audio.setsampwidth(1)
        audio.setframerate(RATE)
        audio.writeframes(SILENT * round(seconds * RATE))


def length_of(cues: Sequence[Mapping[str, Any]]) -> float:
    """The length of an audio that speaks `cues`, of which there is at least one: the end of the last cue and AFTER
    seconds more."""
    if not cues:
        raise ValueError(f"an audio that speaks cues needs at least one cue, not {cues!r}")
    return cues[-1]["end"] + AFTER
