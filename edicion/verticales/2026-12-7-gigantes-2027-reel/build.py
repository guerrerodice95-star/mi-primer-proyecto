"""Reel "7 gigantes avisan sobre 2027": monta cámara + voz (sin los nombres), música original y index.html.

Uso: python3 build.py <bruto> <voz48.wav>
"""
import json, os, subprocess, sys
import numpy as np, scipy.io.wavfile as wf
from scipy.signal import butter, sosfilt, fftconvolve

D = os.path.dirname(os.path.abspath(__file__))
RAW, VOZ = sys.argv[1], sys.argv[2]
SR = 48000
# tramos que se quedan (s del bruto). Los nombres que dice entre medias se cortan (comprobado con Whisper trozo a trozo).
K = [(0.0, 3.84), (6.06, 10.63), (12.49, 16.45), (18.78, 24.18), (25.93, 28.09), (29.41, 32.96), (34.33, 36.76), (38.24, 40.32)]
TXT = [
    ["No", "recuerdo", "un", "momento", "de", "mayor", "incertidumbre", "en", "toda", "mi", "carrera."],
    ["2027", "será", "muy", "complicado.", "Estaré", "en", "corto", "todo", "el", "año."],
    ["Los", "mercados", "están", "entre", "0", "y", "9", "meses", "de", "un", "techo", "importante."],
    ["De", "las", "<i>midterm</i>", "a", "las", "presidenciales", "del", "2028", "se", "abre", "un", "periodo", "particularmente", "arriesgado."],
    ["Veo", "recesión", "en", "el", "2027."],
    ["El", "S&amp;P&nbsp;500", "caerá", "un", "30&nbsp;%", "", "en", "2027."],
    ["La", "burbuja", "reventará", "en", "2027."],
    ["¿Y", "tú", "qué", "opinas?", "Te", "leo", "en", "comentarios."],
]
WHO = [  # iniciales, nombre, oficio (icono + texto)
    ("SD", "STANLEY DRUCKENMILLER", "🏦", "Inversor legendario"),
    ("PTJ", "PAUL TUDOR JONES", "📉", "Fundador de Tudor Investment"),
    ("MB", "MICHAEL BURRY", "🎬", "El de «La gran apuesta»"),
    ("RD", "RAY DALIO", "🌍", "Fundador de Bridgewater"),
    ("LC", "LEON COOPERMAN", "🏛️", "Fundador de Omega Advisors"),
    ("JK", "JOACHIM KLEMENT", "📊", "Estratega de inversiones"),
    ("CE", "CAPITAL ECONOMICS", "🏢", "Consultora macroeconómica"),
]
NAME, TAIL = 1.35, 0.9
qw = json.load(open(f"{D}/qwords.json"))

# ---------- línea de tiempo ----------
L, t = [], 0.0
for i, (a, b) in enumerate(K):
    dur = round(b - a, 3)
    words = [[TXT[i][k], round(t + qw[i][k][1], 3)] for k in range(len(TXT[i]))]
    item = {"t": round(t, 3), "src": a, "dur": dur, "words": words}
    if i < len(WHO):
        item["name"] = round(t + dur, 3); item["who"] = WHO[i]; t += dur + NAME
    else:
        t += dur
    L.append(item)
DUR = round(t + TAIL, 2)
json.dump({"dur": DUR, "L": L}, open(f"{D}/linea.json", "w"), ensure_ascii=False, indent=1)

# ---------- cámara: tramos + imagen congelada durante cada nombre ----------
os.makedirs(f"{D}/assets", exist_ok=True); tmp = f"{D}/.tmp"; os.makedirs(tmp, exist_ok=True)
TAG = ["-color_primaries", "smpte170m", "-color_trc", "smpte170m", "-colorspace", "smpte170m", "-color_range", "tv"]
parts = []
for i, q in enumerate(L):
    hold = NAME if "name" in q else TAIL
    out = f"{tmp}/p{i}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(q["src"]), "-t", str(q["dur"]), "-i", RAW, "-an",
                    "-vf", f"crop=1728:1664:0:704,scale=1080:1040:flags=lanczos,fps=30,tpad=stop_mode=clone:stop_duration={hold},format=yuv420p",
                    "-c:v", "libx264", "-crf", "15", "-preset", "medium", *TAG, out], check=True)
    parts.append(out)
open(f"{tmp}/list.txt", "w").write("".join(f"file '{p}'\n" for p in parts))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt", "-c", "copy", f"{D}/assets/cam.mp4"], check=True)

# ---------- voz ----------
sr, v = wf.read(VOZ); v = v.astype(np.float64) / 32768
if v.ndim > 1: v = v.mean(1)
N = int(DUR * SR); voice = np.zeros(N)
for q in L:
    seg = v[int(q["src"] * SR): int((q["src"] + q["dur"]) * SR)].copy()
    f = int(0.015 * SR); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
    i0 = int(q["t"] * SR); voice[i0:i0 + len(seg)] += seg[:N - i0]
wf.write(f"{D}/assets/voz.wav", SR, (np.clip(voice, -1, 1) * 32767).astype(np.int16))

# ---------- música original (sintetizada aquí, sin copyright; mismo motor que la intro 2027) ----------
rng = np.random.default_rng(2027); tt = np.arange(N) / SR
def lp(x, fc): return sosfilt(butter(2, fc, "low", fs=SR, output="sos"), x)
def hp(x, fc): return sosfilt(butter(2, fc, "high", fs=SR, output="sos"), x)
def env(n, a, r):
    e = np.ones(n); A = int(a * SR); R = int(r * SR); e[:A] = np.linspace(0, 1, A) ** 2; e[-R:] *= np.linspace(1, 0, R) ** 1.5; return e
irn = int(3.0 * SR); ir = rng.normal(0, 1, irn) * np.exp(-np.arange(irn) / SR / 0.9); ir = lp(ir, 5000); ir /= np.abs(ir).sum() ** 0.5 * 18
def verb(x, wet): return x * (1 - wet) + fftconvolve(x, ir)[:len(x)] * wet * 6
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
CH = [[38, 50, 53, 57], [34, 46, 50, 53], [41, 53, 57, 60], [36, 48, 52, 55], [38, 50, 53, 57], [34, 46, 50, 53], [36, 48, 52, 55], [38, 50, 53, 57]]
bounds = [0.0] + [q["name"] for q in L if "name" in q] + [DUR]
pad = np.zeros(N)
for ci in range(len(bounds) - 1):
    s0 = max(0, bounds[ci] - 0.5); s1 = min(DUR, bounds[ci + 1] + 1.0); n = int((s1 - s0) * SR); tl = np.arange(n) / SR; x = np.zeros(n)
    for m in CH[ci % len(CH)]:
        for det in (-0.07, -0.025, 0.025, 0.07):
            f0 = hz(m) * 2 ** (det / 12); ph = rng.uniform(0, 6.28)
            for h in range(1, 9): x += np.sin(2 * np.pi * f0 * h * tl + ph * h) / h * np.exp(-h / 3.2)
    x *= env(n, 0.8 if ci == 0 else 1.2, 1.2); i0 = int(s0 * SR); pad[i0:i0 + n] += x[:N - i0]
pad = lp(pad, 1800) * 0.026
drone = (np.sin(2 * np.pi * hz(26) * tt) + 0.6 * np.sin(2 * np.pi * hz(38) * tt + 1)) * (0.45 + 0.55 * tt / DUR) * env(N, 0.6, 1.5) * 0.06
beat = np.zeros(N)
for q in L[:-1]:
    k = q["t"] + 0.05
    while k < q["name"] - 0.15:
        n = int(0.5 * SR); tl = np.arange(n) / SR; f = 55 * np.exp(-tl * 2.5) + 38
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tl / 0.16) * (1 - np.exp(-tl / 0.006)); i0 = int(k * SR); beat[i0:i0 + n] += x[:N - i0] * 0.16
        k += 60 / (66 if q["t"] < DUR / 2 else 76)
hits = np.zeros(N)
for qi, q in enumerate([q for q in L if "name" in q]):
    n = int(3.0 * SR); tl = np.arange(n) / SR
    boom = (np.sin(2 * np.pi * 44 * tl) + 0.5 * np.sin(2 * np.pi * 66 * tl)) * np.exp(-tl / 0.7) * (1 - np.exp(-tl / 0.03))
    shimmer = (np.sin(2 * np.pi * hz(86) * tl) + 0.6 * np.sin(2 * np.pi * hz(93) * tl)) * np.exp(-tl / 0.7) * (1 - np.exp(-tl / 0.05)) * 0.02
    body = lp(rng.normal(0, 1, n), 900) * np.exp(-tl / 0.5) * (1 - np.exp(-tl / 0.02)) * 0.08
    i0 = int(q["name"] * SR); hits[i0:i0 + n] += (boom * 0.22 + shimmer + body)[:N - i0]
    rn = int(0.5 * SR); riser = hp(rng.normal(0, 1, rn), 1500) * (np.arange(rn) / rn) ** 2.5 * 0.05
    if i0 - rn > 0: hits[i0 - rn:i0] += riser
music = lp(hp(verb(pad + drone, 0.4) + verb(hits, 0.3) + beat, 28), 9000)
duck = np.full(N, 1.0)
for q in L:
    a, b = int(max(0, q["t"] - 0.1) * SR), int((q["t"] + q["dur"] + 0.08) * SR); duck[a:b] = 0.42
k = int(0.12 * SR); duck = np.convolve(duck, np.ones(k) / k, mode="same"); music *= duck
fade = int(TAIL * SR); music[-fade:] *= np.linspace(1, 0, fade) ** 1.3
music = music / np.abs(music).max() * 0.89
wf.write(f"{D}/assets/musica.wav", SR, (music * 32767).astype(np.int16))

html = open(f"{D}/plantilla.tpl").read().replace("__L__", json.dumps(L, ensure_ascii=False)).replace("__DUR__", str(DUR))
open(f"{D}/index.html", "w").write(html)
print("duración", DUR, "· nombres en", [q.get("name") for q in L])
