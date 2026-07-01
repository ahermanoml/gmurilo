#!/usr/bin/env python3
"""Análise do áudio: forma de onda, espectrograma, energia e detecção de fala/silêncio."""
import sys, os
import numpy as np
import librosa
import librosa.display
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

audio = sys.argv[1] if len(sys.argv) > 1 else "Minha gravação 20 (1).mp3"
outdir = sys.argv[2] if len(sys.argv) > 2 else "output"
os.makedirs(outdir, exist_ok=True)

print("Carregando áudio (16 kHz mono)...")
y, sr = librosa.load(audio, sr=16000, mono=True)
dur = len(y) / sr
print(f"Duração: {dur/60:.1f} min")

# 1) Forma de onda (envelope por segundo)
hop = sr  # 1 s
env = np.array([np.abs(y[i:i+hop]).max() for i in range(0, len(y), hop)])
t = np.arange(len(env))
fig, ax = plt.subplots(figsize=(14, 3))
ax.fill_between(t / 60, env, -env, color="#4C72B0", lw=0)
ax.set(xlabel="Tempo (min)", ylabel="Amplitude", title="Forma de onda (envelope)")
fig.tight_layout(); fig.savefig(f"{outdir}/forma_de_onda.png", dpi=120); plt.close(fig)

# 2) Espectrograma (primeiros 5 min para legibilidade)
seg = y[: 5 * 60 * sr]
S = librosa.amplitude_to_db(np.abs(librosa.stft(seg, n_fft=1024, hop_length=512)), ref=np.max)
fig, ax = plt.subplots(figsize=(14, 4))
img = librosa.display.specshow(S, sr=sr, hop_length=512, x_axis="time", y_axis="hz", ax=ax, cmap="magma")
fig.colorbar(img, ax=ax, format="%+2.0f dB")
ax.set(title="Espectrograma — primeiros 5 minutos")
fig.tight_layout(); fig.savefig(f"{outdir}/espectrograma.png", dpi=120); plt.close(fig)

# 3) Fala vs silêncio (RMS por janela de 0,5 s)
frame = sr // 2
rms = np.array([np.sqrt(np.mean(y[i:i+frame]**2)) for i in range(0, len(y), frame)])
limiar = np.percentile(rms, 30)
fala = rms > limiar
pct = 100 * fala.mean()
print(f"Percentual estimado de fala: {pct:.0f}%  (limiar RMS = {limiar:.4f})")
fig, ax = plt.subplots(figsize=(14, 2.5))
ax.plot(np.arange(len(rms)) / 120, rms, lw=0.5, color="#4C72B0")
ax.axhline(limiar, color="#C44E52", ls="--", label="limiar de silêncio")
ax.set(xlabel="Tempo (min)", ylabel="RMS", title=f"Energia — {pct:.0f}% de fala")
ax.legend()
fig.tight_layout(); fig.savefig(f"{outdir}/energia_rms.png", dpi=120); plt.close(fig)

print(f"Gráficos salvos em {outdir}/")
