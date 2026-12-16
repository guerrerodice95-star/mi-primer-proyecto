"""Mezcla voz + música (música a ~-9 dB de la voz donde no habla, más baja debajo de la voz) y deja audio.wav."""
import os, numpy as np, scipy.io.wavfile as wf
D = os.path.dirname(os.path.abspath(__file__))
sr, v = wf.read(f"{D}/assets/voz.wav"); v = v.astype(float) / 32768
_, m = wf.read(f"{D}/assets/musica.wav"); m = m.astype(float) / 32768
n = min(len(v), len(m)); v, m = v[:n], m[:n]
hop = 4800; k = n // hop
vr = np.sqrt((v[:k * hop].reshape(k, hop) ** 2).mean(1)); speech = np.median(vr[vr > vr.max() * 0.1])
mr = np.sqrt((m[:k * hop].reshape(k, hop) ** 2).mean(1)); mus = np.percentile(mr, 90)
m *= speech * 0.36 / mus
x = v + m
wf.write(f"{D}/audio_mix.wav", sr, (np.clip(x / max(1, np.abs(x).max() / 0.95), -1, 1) * 32767).astype(np.int16))
print("ok", round(20 * np.log10(speech), 1), round(20 * np.log10(mus), 1))
