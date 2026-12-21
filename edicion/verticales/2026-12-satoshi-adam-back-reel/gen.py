"""Genera index.html del reel "¿Y si Satoshi moviese sus bitcoins?" (cara a pantalla completa + tweet de Adam Back)."""
import json, os, re
D = os.path.dirname(os.path.abspath(__file__))
RAW_DUR, TAIL = 51.44, 1.2
DUR = round(RAW_DUR + TAIL, 2)
TOP = -390                                  # vídeo 1556x2766 subido 390 px: poco aire encima de la cabeza
face = json.load(open(f"{D}/face.json")); words = json.load(open(f"{D}/words.json"))
ys = sorted(p["y"] for p in face); hs = sorted(p["h"] for p in face)
chin = ys[len(ys) // 2] + TOP + 0.47 * hs[len(hs) // 2]
CARD = int(chin + 30); TWTOP = int(chin + 20); TWH = int(351 * 820 / 593)
CAP = CARD + 230; CAPLOW = TWTOP + TWH + 18
W = [dict(w, w=w["w"].strip()) for w in words]
i = 0
while i < len(W):
    a = W[i]["w"].lower(); b = W[i + 1]["w"].lower() if i + 1 < len(W) else ""; c = W[i + 2]["w"].lower() if i + 2 < len(W) else ""
    if a == "cincuenta" and b == "mil" and c.startswith("millones"):
        W[i]["w"] = "50.000 millones"; W[i]["e"] = W[i + 2]["e"]; del W[i + 1:i + 3]
    i += 1
STY = {"satoshi": "g", "bitcoins": "g", "bitcoin": "g", "millón": "b", "50.000millones": "b", "adam": "g", "back": "g", "moverá": "up", "muerto": "s",
       "quemadas": "s", "especulación": "s", "mover": "up", "vender": "dn", "venda": "dn", "protegerla": "up", "protegerse": "up", "cuántico": "dn",
       "cuánticos": "dn", "temido": "dn", "confianza": "up", "total": "g", "comentarios": "g", "nunca": "s"}
key = lambda t: re.sub(r"[^\wáéíóúñ.]", "", t.lower()).strip(".")
CUTS = [1.56, 8.08, 12.4, 16.0, 20.0, 26.0, 26.16, 32.28, 42.68, 46.04]   # cortes del bruto + entrada/salida del tweet
groups, cur = [], []
for i, w in enumerate(W):
    cur.append(w); nxt = W[i + 1] if i + 1 < len(W) else None
    gap = (nxt["s"] - w["e"]) if nxt else 9
    cross = nxt is not None and any(w["s"] < b <= nxt["s"] for b in (12.35, 26.0))
    if not nxt or cross or w["w"][-1] in ".,?" or len(cur) >= 3 or gap > 0.45 or (len(w["w"]) > 10 and len(cur) >= 2):
        groups.append(cur); cur = []
G = []
for gi, g in enumerate(groups):
    e = groups[gi + 1][0]["s"] if gi + 1 < len(groups) else RAW_DUR
    G.append({"e": round(min(e, g[-1]["e"] + 0.7), 2), "w": [[x["w"], round(x["s"], 2), STY.get(key(x["w"]).replace(" ", ""), "")] for x in g]})
F = [{"t": round(p["t"], 2), "x": round(p["x"], 1)} for p in face]
html = open(f"{D}/plantilla.tpl").read()
for k, v in {"__G__": json.dumps(G, ensure_ascii=False), "__F__": json.dumps(F), "__DUR__": str(DUR), "__CARD__": str(CARD), "__TWTOP__": str(TWTOP), "__CAP__": str(CAP), "__CAPLOW__": str(CAPLOW)}.items():
    html = html.replace(k, v)
open(f"{D}/index.html", "w").write(html)
print("barbilla", int(chin), "tarjetas", CARD, "subtítulos", CAP, "/", CAPLOW, "·", len(G), "grupos")
