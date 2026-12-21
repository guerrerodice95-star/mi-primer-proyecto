"""Genera index.html del reel "Fibonacci: Bitcoin, S&P 500 y Nasdaq" (cara arriba + TradingView abajo con zooms).
Uso: python3 gen.py   (lee words.json, face.json y plantilla.tpl de esta carpeta)
"""
import json, os, re
D = os.path.dirname(os.path.abspath(__file__))
RAW_DUR, TAIL = 92.08, 1.2
DUR = round(RAW_DUR + TAIL, 2)
words = json.load(open(f"{D}/words.json"))
face = json.load(open(f"{D}/face.json"))

# ---- juntar números dichos en varias palabras y corregir la transcripción ----
W = [dict(w, w=w["w"].strip()) for w in words]
def merge(i, n, text):
    W[i]["w"] = text; W[i]["e"] = W[i + n - 1]["e"]; del W[i + 1:i + n]
i = 0
while i < len(W):
    a = W[i]["w"].lower().rstrip(".,"); b = W[i + 1]["w"].lower().rstrip(".,") if i + 1 < len(W) else ""; c = W[i + 2]["w"].lower().rstrip(".,") if i + 2 < len(W) else ""
    if a.isdigit() and b == "mil" and c.isdigit() and len(c) == 3: merge(i, 3, f"{a}.{c}")
    elif a.isdigit() and b == "mil": merge(i, 2, f"{a}.000")
    elif a == "sp" and b == "500": merge(i, 2, "S&P 500")
    else:
        if re.fullmatch(r"\d{4}", a) and not a.startswith(("19", "20")): W[i]["w"] = f"{a[0]}.{a[1:]}" + W[i]["w"][len(a):]
        if a == "05": W[i]["w"] = "0,5"
        if a == "nasdaq": W[i]["w"] = "Nasdaq" + W[i]["w"][6:]
        if a == "fibonacci": W[i]["w"] = "Fibonacci" + W[i]["w"][9:]
        if a == "bitcoin": W[i]["w"] = "Bitcoin" + W[i]["w"][7:]
        i += 1
STY = {"fibonacci": "g", "suelo": "up", "magia": "s", "bitcoin": "g", "s&p500": "g", "nasdaq": "g", "impulso": "up", "impulsar": "up",
       "retroceso": "dn", "retroceden": "dn", "0,5": "b", "3.200": "b", "14.600": "b", "126.000": "b", "4.800": "b", "6.170": "b", "22.800": "b", "2027": "b"}
key = lambda t: re.sub(r"[^\wáéíóúñ&,.]", "", t.lower()).strip(".").replace(" ", "")
groups, cur = [], []
for i, w in enumerate(W):
    cur.append(w); nxt = W[i + 1] if i + 1 < len(W) else None
    gap = (nxt["s"] - w["e"]) if nxt else 9
    cross = nxt is not None and any(w["s"] < b <= nxt["s"] for b in (5.70, 8.55))  # cortes de plano: pantalla completa 5,76–8,6 s
    if not nxt or cross or w["w"][-1] in ".,?" or len(cur) >= 3 or gap > 0.45 or (len(w["w"]) > 10 and len(cur) >= 2):
        groups.append(cur); cur = []
G = []
for gi, g in enumerate(groups):
    e = groups[gi + 1][0]["s"] if gi + 1 < len(groups) else RAW_DUR
    e = min(e, g[-1]["e"] + 0.7)
    for b in (5.76, 8.6):
        if g[0]["s"] < b < e: e = b
    G.append({"e": round(e, 2), "w": [[x["w"], round(x["s"], 2), STY.get(key(x["w"]), "")] for x in g]})
F = [{"t": round(p["t"], 2), "x": round(p["x"], 1)} for p in face]
html = open(f"{D}/plantilla.tpl").read().replace("__G__", json.dumps(G, ensure_ascii=False)).replace("__F__", json.dumps(F)).replace("__DUR__", str(DUR))
open(f"{D}/index.html", "w").write(html)
print(len(G), "grupos ·", " | ".join(" ".join(w[0] for w in g["w"]) for g in G[:60]))
