import re, json, subprocess, os
S = "/tmp/claude-0/-home-user-mi-primer-proyecto/c3e6762d-b6dc-5c1b-bb9c-751bb86646e1/scratchpad"
os.chdir(S + "/r23")
DUR = 25.88
g = open(S + "/r13/gen.py").read()
g = g.replace("DUR = 21.56", "DUR = %.2f" % DUR)
g = g.replace('FIX = {"hype": "HYPE", "XRP": "XRP"}', 'FIX = {"Solan": "Solana", "Hype": "HYPE"}')
a = g.index("STY = {"); b = g.index("}", a) + 1
g = g[:a] + '''STY = {
    "bitcoin": "g", "ethereum": "g", "solana": "g", "hype": "g", "quería": "up", "nadie": "dn", "pesimismo": "dn", "miedo": "dn",
    "aprovecha": "b", "oportunidad": "u", "sígueme": "b", "like": "u", "compras": "s", "todo": "s",
}''' + g[b:]
open("gen.py", "w").write(g)

s = open(S + "/r13/template_base_r13.html").read()
s = s.replace("width: 1728px; height: 1361px; transform-origin", "width: 1728px; height: 1426px; transform-origin")
s = s.replace("width: 1728px; height: 1361px; filter", "width: 1728px; height: 1426px; filter")
CTA = 22.1
s = s.replace('data-start="19.3" data-duration="2.26"', 'data-start="%.2f" data-duration="%.2f"' % (CTA, DUR - CTA))
D = CTA - 19.3
a = s.index("      // ---------- CTA ----------"); b = s.index("      // ---------- captions timeline ----------")
cta = re.sub(r"(\d+\.\d\d)(?=\);| \+ i)", lambda m: "%.2f" % (float(m.group(1)) + D) if float(m.group(1)) > 18 else m.group(1), s[a:b])
s = s[:a] + cta + s[b:]
s = s.replace("</style>", "  .cmc .pr { position: absolute; left: 44px; top: 186px; display: flex; align-items: center; gap: 26px; } .cmc .pr .px, .cmc .pr .ch { position: static; }\n    </style>")
s = s.replace('tl.fromTo(g.el, { opacity: 0, y: 22, scale: 0.95 }, { opacity: 1, y: 0, scale: 1, duration: 0.18, ease: "power2.out" }, g.s);',
              'tl.fromTo(g.el, { opacity: 0, y: 22, scale: 0.95 }, { opacity: 1, y: 0, scale: 1, duration: Math.max(0.04, Math.min(0.18, g.e - g.s - 0.02)), ease: "power2.out" }, g.s);')
open("template_base_r23.html", "w").write(s)

c = open(S + "/r13/scenes.js").read()
rep = [
 ("const SC = 1.12, TOPY = 470;", "const SC = 1.073, TOPY = 470, FY = 391;"),
 ("const FL = 1.42, TEND = 18.9;", "const FL = 1.361, TEND = 17.45;"),
 ('tl.set("#fw", { scale: SC, x: fx(FACE[0].x), y: TOPY - 40 * SC,', 'tl.set("#fw", { scale: SC, x: fx(FACE[0].x), y: FY,'),
 ('tl.to("#topbg", { opacity: 0, duration: 0.4 }, 18.95);', 'tl.to("#topbg", { opacity: 0, duration: 0.4 }, TEND + 0.05);'),
 ('tl.to("#caps", { y: 0, duration: 0.5 }, 18.9);', 'tl.to("#caps", { y: 0, duration: 0.5 }, TEND);'),
 ('const COINS = [["xrp", "XRP"], ["hype", "HYPE"], ["aster", "ASTER"], ["sol", "SOL"]];', 'const COINS = [["eth", "ETH"], ["pump", "PUMP"], ["doge", "DOGE"], ["bnb", "BNB"]];'),
 ("2.48 + i * 0.12);", "2.30 + i * 0.12);"),
 ("tl.to(bpr, { k: 1, duration: 1.7, ease: \"none\", onUpdate: drawB }, 0.0);", "tl.to(bpr, { k: 1, duration: 1.5, ease: \"none\", onUpdate: drawB }, 0.0);"),
 ("duration: 0.3, ease: \"back.out(3)\" }, 1.86);", "duration: 0.3, ease: \"back.out(3)\" }, 1.6);"),
 ("yoyo: true, repeat: 5, ease: \"none\" }, 2.0);", "yoyo: true, repeat: 5, ease: \"none\" }, 1.75);"),
 ("tl.to(bt, { opacity: 0, y: -20, duration: 0.25 }, 2.3);", "tl.to(bt, { opacity: 0, y: -20, duration: 0.25 }, 2.12);"),
 ("stagger: 0.03 }, 3.15);", "stagger: 0.03 }, 3.0);"),
]
for o, n in rep:
    assert o in c, o
    c = c.replace(o, n)
BTC = json.load(open("px/btc_series.json"))
pct = (BTC[-1] / BTC[0] - 1) * 100
c = c.replace("▼ −20,3 %", "▼ −%s %%" % ("%.1f" % abs(pct)).replace(".", ","))
c = c.replace("80.874 $", "{:,}".format(BTC[int(0.74 * (len(BTC) - 1))]).replace(",", ".") + " $")
a = c.index("      const CARDS = ["); b = c.index("      ];", a) + len("      ];")
c = c[:a] + '''      const CARDS = [
        ["btc", "Bitcoin", "BTC", 1, "6.4M", "$100,000", "▲ todos lo querían", "$60,000", "▼ 40.00%", 0.0, 2.86, 3.75],
        ["eth", "Ethereum", "ETH", 2, "4M", "$5,000", "▲ todos lo querían", "$1,600", "▼ 68.00%", 3.82, 7.04, 8.4],
        ["sol", "Solana", "SOL", 7, "2.7M", "$250", "▲ todos lo querían", "$70", "▼ 72.00%", 8.46, 12.12, 13.6],
        ["hype", "Hyperliquid", "HYPE", 9, "265K", "$90", "▲ todos lo querían", "$60", "▼ 33.33%", 13.64, 16.82, 17.45],
      ];''' + c[b:]
c = c.replace("__BTC__", json.dumps(BTC))

c = c.replace("const place = (p) => { ch.style.left = (44 + W(p, 104) * 0.98 + 26) + \"px\"; };", "const place = (p) => { ch.style.left = (44 + px.offsetWidth + 26) + \"px\"; };")
c = c.replace('const COINS = [["eth", "ETH"], ["pump", "PUMP"], ["doge", "DOGE"], ["bnb", "BNB"]];', "const COINS = [];")
c = c.replace("tl.set(bt, { opacity: 1 }, 0);", "tl.set(bt, { opacity: 0 }, 0);")
c = c.replace('"left:0;top:0;width:1080px;height:460px;opacity:1;"', '"left:0;top:0;width:1080px;height:460px;opacity:0;"')
c = c.replace('<div class="ch dn">${c1}</div>', '<div class="ch ${c1[0] === "▲" ? "up" : "dn"}">${c1}</div>')
c = c.replace("tl.call(() => { px.textContent = p1; ch.textContent = c1; place(p1); }, null, tin);", 'const cls = (t) => "ch " + (t[0] === "▲" ? "up" : "dn");\n        tl.call(() => { px.textContent = p1; ch.textContent = c1; ch.className = cls(c1); place(p1); }, null, tin);')
c = c.replace("tl.call(() => { px.textContent = p2; ch.textContent = c2; place(p2); }, null, t2);", "tl.call(() => { px.textContent = p2; ch.textContent = c2; ch.className = cls(c2); place(p2); }, null, t2);")
c = c.replace("tl.call(() => { px.textContent = p1; ch.textContent = c1; place(p1); }, null, t2 - 0.01);", "tl.call(() => { px.textContent = p1; ch.textContent = c1; ch.className = cls(c1); place(p1); }, null, t2 - 0.01);")
c += """
      // ---------- 17.5-22: fear in the market (real CoinMarketCap index) ----------
      const fg = mk(`<span style="font-size:60px">😱</span><div><b style="display:block;font-size:44px;font-weight:900">MIEDO EXTREMO · 11/100</b><span style="font-size:26px;font-weight:700;opacity:.85">Fear &amp; Greed · CoinMarketCap · hoy</span></div>`, "ov", "left:70px;top:230px;display:flex;align-items:center;gap:20px;padding:18px 30px 18px 18px;border-radius:28px;background:rgba(20,10,10,.55);border:1.5px solid rgba(255,122,126,.6);-webkit-backdrop-filter:blur(18px);backdrop-filter:blur(18px);");
      tl.fromTo(fg, { opacity: 0, y: 30, scale: 0.8 }, { opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "back.out(2)" }, 19.82);
      tl.to(fg, { opacity: 0, duration: 0.25 }, 21.9);
"""
open("scenes.js", "w").write(c)
t = s.replace("__CHART__", c)
open("template.html", "w").write(t)
subprocess.run(["python3", "gen.py", "words.json", "proj/index.html", "template.html", "face.json"], check=True)
print("pct", pct)
