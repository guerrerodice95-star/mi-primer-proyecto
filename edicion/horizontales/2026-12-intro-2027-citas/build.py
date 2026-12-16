"""Intro "2027" (citas de grandes inversores): genera index.html, la voz sin los nombres y una música original sintetizada.

Uso: python3 build.py <voz48.wav del bruto>
Salida: index.html, assets/voz.wav, assets/musica.wav, linea.json
"""
import json, os, sys
import numpy as np, scipy.io.wavfile as wf
from scipy.signal import butter, sosfilt, fftconvolve

D = os.path.dirname(os.path.abspath(__file__))
SR = 48000
# tramos del bruto que se quedan (la frase); el nombre que dice después se corta
# fin de cada frase medido en la última vocal ("-te" de importante/veintisiete), antes de que empiece el nombre
Q = [(0.00, 4.06), (6.33, 10.88), (12.68, 16.64), (18.96, 24.42), (26.10, 28.29), (29.58, 33.15), (34.50, 37.25)]
TXT = [
    ["No", "recuerdo", "un", "momento", "de", "mayor", "incertidumbre", "en", "toda", "mi", "carrera."],
    ["2027", "será", "muy", "complicado.", "Estaré", "en", "corto", "todo", "el", "año."],
    ["Los", "mercados", "están", "entre", "0", "y", "9", "meses", "de", "un", "techo", "importante."],
    ["De", "las", "<i>midterm</i>", "a", "las", "presidenciales", "del", "2028", "se", "abre", "un", "periodo", "particularmente", "arriesgado."],
    ["Veo", "recesión", "en", "el", "2027."],
    ["El", "S&amp;P&nbsp;500", "caerá", "un", "30&nbsp;%", "", "en", "2027."],
    ["La", "burbuja", "reventará", "en", "2027."],
]
WHO = [
    ("STANLEY DRUCKENMILLER", "Inversor legendario · Duquesne Family Office"),
    ("PAUL TUDOR JONES", "Fundador de Tudor Investment"),
    ("MICHAEL BURRY", "El inversor de «La gran apuesta»"),
    ("RAY DALIO", "Fundador de Bridgewater Associates"),
    ("LEON COOPERMAN", "Fundador de Omega Advisors"),
    ("JOACHIM KLEMENT", "Estratega de inversiones"),
    ("CAPITAL ECONOMICS", "Consultora de análisis macroeconómico"),
]
OPEN, PRE, HOLD, GAP, LAST_HOLD, TAIL = 1.3, 0.25, 1.55, 0.45, 2.3, 1.1
qw = json.load(open(f"{D}/qwords.json"))

# ---------- línea de tiempo ----------
L, t = [], OPEN
for i, (a, b) in enumerate(Q):
    dur = b - a
    name = t + dur + PRE
    hold = LAST_HOLD if i == len(Q) - 1 else HOLD
    words = [[TXT[i][k], round(t + qw[i][k][1], 3)] for k in range(len(TXT[i]))]
    L.append({"t": round(t, 3), "src": a, "dur": round(dur, 3), "name": round(name, 3), "out": round(name + hold, 3), "words": words, "who": WHO[i]})
    t = name + hold + GAP
DUR = round(L[-1]["out"] + TAIL, 2)
json.dump({"dur": DUR, "L": L}, open(f"{D}/linea.json", "w"), ensure_ascii=False, indent=1)

# ---------- voz ----------
sr, v = wf.read(sys.argv[1]); v = v.astype(np.float64) / 32768
if v.ndim > 1: v = v.mean(1)
voice = np.zeros(int(DUR * SR))
for q in L:
    seg = v[int(q["src"] * SR): int((q["src"] + q["dur"]) * SR)].copy()
    f = int(0.015 * SR); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
    i0 = int(q["t"] * SR); voice[i0:i0 + len(seg)] += seg

# ---------- música original (todo sintetizado aquí: sin copyright) ----------
rng = np.random.default_rng(2027)
N = len(voice); tt = np.arange(N) / SR
mus = np.zeros(N)
def lp(x, fc, order=2): return sosfilt(butter(order, fc, "low", fs=SR, output="sos"), x)
def hp(x, fc, order=2): return sosfilt(butter(order, fc, "high", fs=SR, output="sos"), x)
def env(n, a, r):
    e = np.ones(n); A = int(a * SR); R = int(r * SR)
    e[:A] = np.linspace(0, 1, A) ** 2; e[-R:] *= np.linspace(1, 0, R) ** 1.5; return e
# reverb: ruido con caída exponencial
irn = int(3.2 * SR); ir = rng.normal(0, 1, irn) * np.exp(-np.arange(irn) / SR / 0.9); ir = lp(ir, 5000); ir /= np.abs(ir).sum() ** 0.5 * 18
def verb(x, wet=0.35): return x * (1 - wet) + fftconvolve(x, ir)[:len(x)] * wet * 6
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
# progresión Re menor: i - VI - III - VII - i - VI - VII(→ final i)
CH = [[38, 50, 53, 57], [34, 46, 50, 53], [41, 53, 57, 60], [36, 48, 52, 55], [38, 50, 53, 57], [34, 46, 50, 53], [36, 48, 52, 55]]
bounds = [0.0] + [q["name"] for q in L[:-1]] + [DUR]
pad = np.zeros(N)
for ci in range(len(L)):
    s0 = max(0, bounds[ci] - 0.6); s1 = min(DUR, bounds[ci + 1] + 1.2)
    n = int((s1 - s0) * SR); tl = np.arange(n) / SR; x = np.zeros(n)
    for m in CH[ci]:
        for det in (-0.07, -0.025, 0.025, 0.07):
            f0 = hz(m) * 2 ** (det / 12)
            ph = rng.uniform(0, 6.28)
            for h in range(1, 9):  # sierra suavizada (cuerdas)
                x += np.sin(2 * np.pi * f0 * h * tl + ph * h) / h * np.exp(-h / 3.2)
    x *= env(n, 1.6, 1.4) * (1 + 0.12 * np.sin(2 * np.pi * 0.23 * tl))
    i0 = int(s0 * SR); pad[i0:i0 + n] += x[:N - i0]
pad = lp(pad, 1800) * 0.026
# dron grave que va creciendo
drone = (np.sin(2 * np.pi * hz(26) * tt) + 0.6 * np.sin(2 * np.pi * hz(38) * tt + 1)) * (0.35 + 0.65 * tt / DUR)
drone *= env(N, 2.5, 2.0) * 0.06
# latido suave durante las frases (60 lpm), que acelera un poco en la segunda mitad
beat = np.zeros(N)
for q in L:
    bpm = 60 if q["t"] < DUR * 0.5 else 72
    k = q["t"] + 0.05
    while k < q["name"] - 0.2:
        n = int(0.5 * SR); tl = np.arange(n) / SR
        f = 55 * np.exp(-tl * 2.5) + 38
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tl / 0.16) * (1 - np.exp(-tl / 0.006))
        i0 = int(k * SR); beat[i0:i0 + n] += x[:N - i0] * 0.16
        k += 60 / bpm
# golpe épico (suave, sin chasquido) en cada nombre + subida de ruido antes
hits = np.zeros(N)
for qi, q in enumerate(L):
    big = 1.35 if qi == len(L) - 1 else 1.0
    n = int(3.5 * SR); tl = np.arange(n) / SR
    boom = (np.sin(2 * np.pi * 44 * tl) + 0.5 * np.sin(2 * np.pi * 66 * tl)) * np.exp(-tl / 0.7) * (1 - np.exp(-tl / 0.03))
    shimmer = (np.sin(2 * np.pi * hz(86) * tl) + 0.6 * np.sin(2 * np.pi * hz(93) * tl)) * np.exp(-tl / 0.7) * (1 - np.exp(-tl / 0.05)) * 0.02
    body = lp(rng.normal(0, 1, n), 900) * np.exp(-tl / 0.5) * (1 - np.exp(-tl / 0.02)) * 0.08
    x = (boom * 0.22 + shimmer + body) * big
    i0 = int(q["name"] * SR); hits[i0:i0 + n] += x[:N - i0]
    rn = int(0.7 * SR); rl = np.arange(rn) / rn
    riser = hp(rng.normal(0, 1, rn), 1500) * rl ** 2.5 * 0.05
    j0 = i0 - rn
    if j0 > 0: hits[j0:i0] += riser
music = verb(pad + drone, 0.4) + verb(hits, 0.3) + beat
music = lp(hp(music, 28), 9000)
# el bajo de la música cuando habla (ducking) y sube en los nombres
duck = np.full(N, 1.0)
for q in L:
    a, b = int((q["t"] - 0.15) * SR), int((q["t"] + q["dur"] + 0.1) * SR)
    duck[a:b] = 0.42
k = int(0.12 * SR); duck = np.convolve(duck, np.ones(k) / k, mode="same")
music *= duck
fade = int(TAIL * SR); music[-fade:] *= np.linspace(1, 0, fade) ** 1.3
os.makedirs(f"{D}/assets", exist_ok=True)
def save(p, x):
    x = x / max(1e-9, np.abs(x).max()) * 0.89
    wf.write(p, SR, (x * 32767).astype(np.int16))
save(f"{D}/assets/musica.wav", music)
wf.write(f"{D}/assets/voz.wav", SR, (np.clip(voice, -1, 1) * 32767).astype(np.int16))

# ---------- index.html ----------
html = open(f"{D}/plantilla.tpl").read().replace("__L__", json.dumps(L, ensure_ascii=False)).replace("__DUR__", str(DUR))
open(f"{D}/index.html", "w").write(html)
print("duración", DUR, "s · nombres en", [q["name"] for q in L])
