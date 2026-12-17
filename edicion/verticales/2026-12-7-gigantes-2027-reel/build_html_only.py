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


html = open(f"{D}/plantilla.tpl").read().replace("__L__", json.dumps(L, ensure_ascii=False)).replace("__DUR__", str(DUR))
open(f"{D}/index.html", "w").write(html); print('html ok')
