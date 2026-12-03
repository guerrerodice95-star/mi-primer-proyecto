import re, json, subprocess, os
S = "/tmp/claude-0/-home-user-mi-primer-proyecto/c3e6762d-b6dc-5c1b-bb9c-751bb86646e1/scratchpad"
os.chdir(S + "/r24")
TL = json.load(open("timeline.json")); DUR = TL["DUR"]; QP = TL["qpos"]
g = open(S + "/r12/gen.py").read()
g = g.replace("DUR = 36.2", "DUR = %.2f" % DUR)
g = g.replace('FIX = {"comprado?": "compro?", "3915": "3.915"}', 'FIX = {"Hype.": "HYPE.", "Hype": "HYPE", "Link.": "LINK.", "cien": "x100", "por": "por"}')
a = g.index("STY = {"); b = g.index("}", a) + 1
g = g[:a] + '''STY = {
    "solana": "g", "hype": "g", "bitcoin": "b", "xrp": "g", "bnb": "g", "link": "g", "dogecoin": "g", "pepe": "g",
    "duda": "s", "chicharras": "dn", "x100": "b", "compre": "dn", "comentarios": "u", "ti": "s",
}''' + g[b:]
# speaker tagging: interviewer words get style "q"; groups never mix speakers
g = g.replace("def style(w):\n    return STY.get(key(w[\"w\"]), \"\")",
 "QP = %s\ndef isq(w): return any(a - 0.3 <= w['s'] <= b + 0.2 for a, b in QP)\ndef style(w):\n    return 'q' if isq(w) else STY.get(key(w[\"w\"]), \"\")" % json.dumps(QP))
g = g.replace("if not nxt or end_punct", "if not nxt or (isq(w) != isq(nxt)) or end_punct")
g = g.replace('"stop loss" + W[k + 1]["w"][4:]', '"stop loss" + W[k + 1]["w"][4:]')
# "por cien" -> "x100"
g = g.replace("W = J\n", "W = J\nK = []\nfor w in W:\n    if K and K[-1]['w'].lower() == 'por' and w['w'].lower().startswith('x100'):\n        K[-1] = {'w': 'x100', 's': K[-1]['s'], 'e': w['e']}; continue\n    K.append(w)\nW = K\n", 1)
assert "isq(w) != isq(nxt)" in g and "QP =" in g
open("gen.py", "w").write(g)

s = open(S + "/r12/template_base_r12.html").read()
s = s.replace("width: 1728px; height: 1187px; transform-origin", "width: 1728px; height: 1404px; transform-origin")
s = s.replace("width: 1728px; height: 1187px; filter", "width: 1728px; height: 1404px; filter")
a = s.index('      <div id="card">'); b = s.index('      <div id="vignette"')
s = s[:a] + s[b:]
CTA = round(DUR - 1.88, 2); D = CTA - 34.35
s = s.replace('data-start="34.35" data-duration="1.85"', 'data-start="%.2f" data-duration="1.88"' % CTA)
a = s.index("      // ---------- CTA ----------"); b = s.index("      // ---------- captions timeline ----------")
cta = re.sub(r"(3[456]\.\d\d)(?=\);| \+ i)", lambda m: "%.2f" % (float(m.group(1)) + D), s[a:b])
s = s[:a] + cta + s[b:]
s = s.replace('tl.fromTo(g.el, { opacity: 0, y: 22, scale: 0.95 }, { opacity: 1, y: 0, scale: 1, duration: 0.18, ease: "power2.out" }, g.s);',
              'tl.fromTo(g.el, { opacity: 0, y: 22, scale: 0.95 }, { opacity: 1, y: 0, scale: 1, duration: Math.max(0.04, Math.min(0.18, g.e - g.s - 0.02)), ease: "power2.out" }, g.s);')
s = s.replace("</style>", '''      .w.q { color: #9fd8ff; font-weight: 700; font-style: italic; text-shadow: 0 4px 0 rgba(0,0,0,0.35), 0 6px 26px rgba(0,0,0,0.75); }
      .cg.iv::before { content: "🎙"; font-size: 56px; margin-right: 6px; }
      .coin { position: absolute; display: flex; align-items: center; gap: 16px; padding: 14px 28px 14px 14px; border-radius: 999px; white-space: nowrap;
        background: linear-gradient(135deg, rgba(255,255,255,.22), rgba(255,255,255,.07)); -webkit-backdrop-filter: blur(20px) saturate(1.3) brightness(.75); backdrop-filter: blur(20px) saturate(1.3) brightness(.75);
        border: 1.5px solid rgba(255,255,255,.35); box-shadow: 0 20px 50px rgba(0,0,0,.45), inset 0 1px 0 rgba(255,255,255,.35); opacity: 0; }
      .coin img { width: 74px; height: 74px; border-radius: 50%; } .coin b { font-size: 44px; font-weight: 900; } .coin small { display: block; font-size: 24px; font-weight: 700; color: #f0d488; }
    </style>''')
open("template_base_r24.html", "w").write(s)
t = s.replace("__CHART__", open("scenes.js").read()).replace("__TL__", json.dumps(TL))
open("template.html", "w").write(t)
subprocess.run(["python3", "gen.py", "vwords.json", "proj/index.html", "template.html", "face.json"], check=True)
h = open("proj/index.html").read()
# mark interviewer groups for the mic icon
h = h.replace('e.className = "cg" + (g.hook ? " hook" : "");', 'e.className = "cg" + (g.hook ? " hook" : "") + (g.w.every((x) => x[2] === "q") ? " iv" : "");')
open("proj/index.html", "w").write(h)
