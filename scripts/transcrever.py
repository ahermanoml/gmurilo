#!/usr/bin/env python3
"""Transcreve um áudio com faster-whisper e salva .txt e .srt."""
import sys, os
from faster_whisper import WhisperModel

def fmt_ts(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}".replace('.', ',')

audio = sys.argv[1] if len(sys.argv) > 1 else "Minha gravação 20 (1).mp3"
model_size = sys.argv[2] if len(sys.argv) > 2 else "small"
out = sys.argv[3] if len(sys.argv) > 3 else "output/transcricao"

model = WhisperModel(model_size, device="cpu", compute_type="int8")
segments, info = model.transcribe(audio, language="pt", vad_filter=True)

os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out + ".txt", "w") as ftxt, open(out + ".srt", "w") as fsrt:
    for i, seg in enumerate(segments, 1):
        line = f"[{seg.start:8.1f}s] {seg.text.strip()}"
        print(line, flush=True)
        ftxt.write(line + "\n")
        fsrt.write(f"{i}\n{fmt_ts(seg.start)} --> {fmt_ts(seg.end)}\n{seg.text.strip()}\n\n")
print(f"\nSalvo em {out}.txt e {out}.srt")
