"""Align words in a reel mp3 with faster-whisper.

Usage: ~/workspace/video-tools/roblox-reels-venv/bin/python align_words.py <mp3>

Prints JSON segments with per-word start and end times. The av.open
monkeypatch drops the metadata_errors keyword that faster-whisper 1.2.1
passes to PyAV 19, which rejects it. Use the timing from this output and
the spelling from the burned text in the video, never the Whisper spelling
alone.
"""
import av
_orig_open = av.open

def patched_open(*a, **k):
    k.pop("metadata_errors", None)
    return _orig_open(*a, **k)

av.open = patched_open

import json
import sys

from faster_whisper import WhisperModel

model = WhisperModel("tiny", device="cpu", compute_type="int8")
segments, _info = model.transcribe(
    sys.argv[1], language="en", word_timestamps=True, vad_filter=True
)
out = []
for s in segments:
    out.append(
        {
            "start": round(s.start, 2),
            "end": round(s.end, 2),
            "text": s.text.strip(),
            "words": [
                {"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2)}
                for w in s.words
            ],
        }
    )
print(json.dumps(out, indent=2, ensure_ascii=False))
