"""Genera index.html del reel "vela diaria" a partir de transcripcion (words.json)."""
import json, re, sys

words = json.load(open(sys.argv[1]))
out = sys.argv[2]
DUR = 51.84

# ---- merge split numbers ("15" ".500", "22" "%") ----
W = []
for w in words:
    t = w["w"]
    if W and ((t.startswith(".") or t.startswith(",")) and t[1:2].isdigit() or t.startswith("%")) and W[-1]["w"].rstrip(".,").isdigit():
        W[-1]["w"] = W[-1]["w"] + t; W[-1]["e"] = w["e"]; continue
    W.append(dict(w))
for w in W:
    w["w"] = w["w"].replace(" ", "")

def key(t): return re.sub(r"[^\wáéíóúñ%.]", "", t.lower()).strip(".")
FIX = {"Hype.": "HYPE.", "Hype": "HYPE", "Link.": "LINK.", "cien": "x100", "por": "por"}
for w in W:
    w["w"] = FIX.get(w["w"], w["w"])
# "stop loss" as one token
J = []; k = 0
while k < len(W):
    if k + 1 < len(W) and W[k]["w"].lower() == "stop" and W[k + 1]["w"].lower().startswith("loss"):
        J.append({"w": "stop loss" + W[k + 1]["w"][4:], "s": W[k]["s"], "e": W[k + 1]["e"]}); k += 2
    else:
        J.append(W[k]); k += 1
W = J
K = []
for w in W:
    if K and K[-1]['w'].lower() == 'por' and w['w'].lower().startswith('x100'):
        K[-1] = {'w': 'x100', 's': K[-1]['s'], 'e': w['e']}; continue
    K.append(w)
W = K
STY = {
    "solana": "g", "hype": "g", "bitcoin": "b", "xrp": "g", "bnb": "g", "link": "g", "dogecoin": "g", "pepe": "g",
    "duda": "s", "chicharras": "dn", "x100": "b", "compre": "dn", "comentarios": "u", "ti": "s",
}
QP = [[0.05, 2.430333333333333], [5.23, 7.567666666666668], [15.03, 20.418333333333333], [24.63, 28.354333333333333], [32.07, 33.49033333333333], [37.99, 40.647666666666666]]
def isq(w): return any(a - 0.3 <= w['s'] <= b + 0.2 for a, b in QP)
def style(w):
    return 'q' if isq(w) else STY.get(key(w["w"]), "")

# ---- group words ----
groups = []
cur = []
for i, w in enumerate(W):
    cur.append(w)
    nxt = W[i + 1] if i + 1 < len(W) else None
    end_punct = w["w"][-1] in ".,?"
    gap = (nxt["s"] - w["e"]) if nxt else 9
    long_word = len(w["w"]) > 11
    if not nxt or (isq(w) != isq(nxt)) or end_punct or len(cur) >= 3 or gap > 0.45 or (long_word and len(cur) >= 2):
        groups.append(cur); cur = []
G = []
for gi, g in enumerate(groups):
    s = g[0]["s"]
    e = groups[gi + 1][0]["s"] if gi + 1 < len(groups) else DUR
    e = min(e, g[-1]["e"] + 0.7) if gi + 1 < len(groups) else DUR
    G.append({"e": round(e, 2), "hook": 1 if s < 1.0 else 0, "w": [[x["w"], round(x["s"], 2), style(x)] for x in g]})

face = open(sys.argv[4]).read() if len(sys.argv) > 4 else "[]"
html = open(sys.argv[3]).read().replace("__G__", json.dumps(G, ensure_ascii=False)).replace("__DUR__", str(DUR)).replace("__FACE__", face)
open(out, "w").write(html)
print(len(G), "grupos")
