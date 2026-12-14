"""Genera index.html del reel "a Bitcoin lo han matado 6 veces" a partir de words.json y face.json."""
import json, re, sys, os
D = os.path.dirname(os.path.abspath(__file__))
DUR = 114.08
words = json.load(open(f"{D}/words.json"))
face = json.load(open(f"{D}/face.json"))

# ---- juntar números partidos y corregir transcripción ----
W = []
for w in words:
    t = w["w"].strip()
    if W and (t == "%" or (t[:1] in ".," and t[1:2].isdigit())) and W[-1]["w"].rstrip(".,").isdigit():
        W[-1]["w"] += (" %" if t == "%" else t); W[-1]["e"] = w["e"]; continue
    W.append(dict(w, w=t))
def num(t):
    m = re.fullmatch(r"(\d{4,})([.,]?)", t)
    if m and not (len(m.group(1)) == 4 and m.group(1).startswith(("19", "20"))):
        return f"{int(m.group(1)):,}".replace(",", ".") + m.group(2)
    return t
FIX = {"MT": "Mt.", "COVID": "COVID", "esta": "esta"}
for i, w in enumerate(W):
    w["w"] = FIX.get(w["w"], num(w["w"]))
    if w["w"] == "partir" and i and W[i - 1]["w"] == "vez":
        w["w"] = "a partir"  # Whisper se comió la "a"
STY = {"matado": "dn", "matar": "dn", "matan": "dn", "mataron": "dn", "tumba": "dn", "bitcoin": "g", "jesucristo": "s", "resucita": "up",
       "2011": "b", "2015": "b", "covid": "dn", "luna": "dn", "ftx": "dn", "recupera": "up", "recuperado": "up", "recuperar": "up",
       "muerto": "s", "roto": "s", "seis": "b", "históricos": "up", "normal": "u", "bajista": "dn", "definitiva": "s"}
key = lambda t: re.sub(r"[^\wáéíóúñ]", "", t.lower())

groups, cur = [], []
for i, w in enumerate(W):
    cur.append(w)
    nxt = W[i + 1] if i + 1 < len(W) else None
    gap = (nxt["s"] - w["e"]) if nxt else 9
    if not nxt or w["w"][-1] in ".,?" or len(cur) >= 3 or gap > 0.45 or (len(w["w"]) > 10 and len(cur) >= 2):
        groups.append(cur); cur = []
G = []
for gi, g in enumerate(groups):
    e = groups[gi + 1][0]["s"] if gi + 1 < len(groups) else DUR - 2.9
    e = min(e, g[-1]["e"] + 0.7)
    G.append({"e": round(e, 2), "w": [[x["w"], round(x["s"], 2), STY.get(key(x["w"]), "")] for x in g]})
# seguimiento de cara: x del centro de la cara en el lienzo de 1508 px -> desplazamiento de la ventana de 1080
F = [{"t": round(p["t"], 2), "x": round(p["x"], 1)} for p in face]
html = open(f"{D}/plantilla.html").read().replace("__G__", json.dumps(G, ensure_ascii=False)).replace("__F__", json.dumps(F)).replace("__DUR__", str(DUR))
open(f"{D}/index.html", "w").write(html)
print(len(G), "grupos")
