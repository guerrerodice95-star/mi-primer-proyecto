<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <style>
      @font-face { font-family: "Inter"; font-weight: 700; src: url(assets/fonts/inter-latin-700-normal.woff2) format("woff2"); }
      @font-face { font-family: "Inter"; font-weight: 800; src: url(assets/fonts/inter-latin-800-normal.woff2) format("woff2"); }
      @font-face { font-family: "Inter"; font-weight: 900; src: url(assets/fonts/inter-latin-900-normal.woff2) format("woff2"); }
      @font-face { font-family: "InstrumentSerif"; font-style: italic; src: url(assets/fonts/instrument-serif-latin-400-italic.woff2) format("woff2"); }
      :root { --gold: #c9a54c; --gold-hi: #f0d488; }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1080px; height: 1920px; overflow: hidden; background: #0b0a08; }
      #root { position: relative; width: 1080px; height: 1920px; overflow: hidden; font-family: "Inter", sans-serif; background: #0b0a08; }
      .clip { position: absolute; }
      /* cara 0–720 (ventana de 1080 sobre vídeo de 1660 que sigue la cara) */
      #fwin { position: absolute; left: 0; top: 0; width: 1080px; height: 720px; overflow: hidden; }
      #fw { position: absolute; left: 0; top: 0; width: 1080px; height: 720px; transform-origin: 540px 300px; }
      #track { position: absolute; left: 0; top: 0; width: 1430px; height: 720px; }
      #face { position: absolute; left: 0; top: 0; width: 1430px; height: 720px; }
      /* gráfico 860–1740 con zooms */
      #panel { position: absolute; left: 0; top: 860px; width: 1080px; height: 880px; overflow: hidden; background: #e7e7e7; }
      #scrw { position: absolute; left: 0; top: 0; width: 2166px; height: 1296px; transform-origin: 0 0; }
      #scr { position: absolute; left: 0; top: 0; width: 2166px; height: 1296px; }
      #ffs { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
      .cw.low { top: 1330px; }
      #edge { position: absolute; left: 0; top: 856px; width: 1080px; height: 4px; background: linear-gradient(90deg, transparent, var(--gold-hi), transparent); box-shadow: 0 0 18px rgba(240,212,136,0.6); }
      /* chips */
      .chip { position: absolute; display: flex; align-items: center; gap: 12px; padding: 10px 24px 10px 14px; border-radius: 999px; white-space: nowrap;
        background: rgba(16,13,9,0.9); border: 2px solid rgba(201,165,76,0.75); box-shadow: 0 10px 26px rgba(0,0,0,0.4); }
      .chip i { font-style: normal; font-size: 34px; } .chip b { font-weight: 900; font-size: 32px; color: #fff; letter-spacing: 0.02em; }
      .tag { position: absolute; left: 50%; padding: 12px 30px; border-radius: 18px; white-space: nowrap; font-weight: 900; font-size: 40px; color: #1a1408;
        background: linear-gradient(180deg, var(--gold-hi), var(--gold)); box-shadow: 0 12px 30px rgba(0,0,0,0.45), 0 0 34px rgba(201,165,76,0.5); }
      .tag.green { background: linear-gradient(180deg, #5ef0a8, #22b26f); color: #04140c; box-shadow: 0 12px 30px rgba(0,0,0,0.45), 0 0 34px rgba(47,211,138,0.45); }
      /* subtítulos centrados en la franja 720–856 */
      #caps { position: absolute; inset: 0; pointer-events: none; }
      .cw { position: absolute; left: 50px; right: 50px; top: 720px; height: 136px; display: flex; align-items: center; justify-content: center; }
      .cg { display: flex; flex-wrap: nowrap; justify-content: center; align-items: baseline; gap: 0 16px; }
      .w { position: relative; display: inline-block; font-weight: 800; font-size: 62px; line-height: 1.14; color: #fff; opacity: 0.38; white-space: nowrap; }
      .w.s { margin: 0 4px; font-family: "InstrumentSerif", serif; font-style: italic; font-weight: 400; font-size: 80px; color: #f6e6b8; }
      .w.g { color: var(--gold-hi); } .w.up { color: #6fe0a6; } .w.dn { color: #ff7a7e; }
      .w.b { padding: 0 16px; border-radius: 14px; font-weight: 900; color: #1a1408; background: linear-gradient(180deg, var(--gold-hi), var(--gold)); }
      /* pastilla de Instagram */
      #ig { position: absolute; left: 90px; right: 90px; top: 520px; height: 150px; border-radius: 34px; background: #ffffff; opacity: 0;
        display: flex; align-items: center; padding: 0 26px; gap: 24px; box-shadow: 0 24px 60px rgba(0,0,0,0.55); }
      #ig img { width: 104px; height: 104px; border-radius: 50%; object-fit: cover; flex: none; box-shadow: 0 0 0 4px #fff, 0 0 0 7px #d62976; }
      #igName { flex: 1; font-weight: 800; font-size: 40px; color: #111; white-space: nowrap; }
      #igBtn { position: relative; flex: none; width: 220px; height: 88px; border-radius: 18px; background: #0095f6; color: #fff; font-weight: 800; font-size: 38px; display: flex; align-items: center; justify-content: center; }
      #igBtn .on { position: absolute; inset: 0; border-radius: 18px; background: #efefef; color: #111; display: flex; align-items: center; justify-content: center; opacity: 0; }
      #igSave { position: relative; flex: none; width: 88px; height: 88px; border-radius: 18px; background: #efefef; display: flex; align-items: center; justify-content: center; margin-left: -8px; }
      #igSave svg { width: 46px; height: 46px; }
      #tap { position: absolute; width: 70px; height: 70px; left: 0; top: 0; opacity: 0; filter: drop-shadow(0 6px 10px rgba(0,0,0,0.6)); }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="__DUR__" data-width="1080" data-height="1920">
      <div id="fwin"><div id="fw"><div id="track"><video id="face" class="clip" data-start="0" data-duration="__DUR__" data-track-index="0" src="assets/face.mp4" muted playsinline></video></div></div></div>
      <div id="panel"><div id="scrw"><video id="scr" class="clip" data-start="0" data-duration="__DUR__" data-track-index="1" src="assets/screen.mp4" muted playsinline></video></div></div>
      <div id="edge" class="clip" data-start="0" data-duration="__DUR__" data-track-index="2"></div>
      <div id="chips" class="clip" data-start="0" data-duration="__DUR__" data-track-index="3" style="position:absolute;inset:0;"></div>
      <video id="ffs" class="clip" data-start="5.693" data-duration="2.907" data-media-start="0" data-track-index="6" src="assets/facefull.mp4" muted playsinline></video>
      <div id="caps" class="clip" data-start="0" data-duration="__DUR__" data-track-index="4"></div>
      <div id="cta" class="clip" data-start="0" data-duration="__DUR__" data-track-index="7" style="position:absolute;inset:0;">
        <div id="ig"><img src="assets/perfil.png" alt="" /><div id="igName">@TheCryptons_</div><div id="igBtn">Seguir<div class="on">Siguiendo</div></div>
          <div id="igSave"><svg viewBox="0 0 24 24"><path id="bmk" d="M6 3h12v18l-6-4.5L6 21z" fill="none" stroke="#111" stroke-width="2" stroke-linejoin="round"/></svg></div></div>
        <svg id="tap" viewBox="0 0 24 24"><path d="M3 2l17 9.5-7.4 1.6L9.4 20z" fill="#fff" stroke="#111" stroke-width="1.4" stroke-linejoin="round"/></svg>
      </div>
    </div>
    <script>
      const DUR = __DUR__;
      const $ = (s) => document.querySelector(s);
      const tl = gsap.timeline({ paused: true });
      const sm = (u) => (u <= 0 ? 0 : u >= 1 ? 1 : u * u * (3 - 2 * u));
      // ---------- zooms en el gráfico (ventanas en px del recorte 3610x2160; vídeo a 0,6) ----------
      const FULL = [1805, 1080, 3610];
      const Z = [ // [inicio, fin de la transición, ventana]
        [0, 0, FULL],
        [3.0, 3.8, [760, 1300, 1700]],     // mínimo del ciclo pasado (2018–2019)
        [8.6, 9.4, FULL],
        [19.2, 20.0, [1650, 820, 1550]],   // 0,5 de Fibonacci ≈ 14.600 $
        [25.4, 26.2, FULL],
        [35.2, 36.0, [1900, 1060, 1800]],  // ahora: mismo punto, zona de suelo
        [45.7, 46.2, FULL],                // S&P 500
        [53.3, 54.1, [2000, 1050, 1600]],  // retroceso a 4.800
        [60.6, 61.4, FULL],
        [65.9, 66.7, [2860, 820, 1500]],   // objetivo 6.170
        [70.5, 71.0, FULL],                // Nasdaq
        [76.3, 77.1, [1850, 1050, 1700]],  // zona 0,5
        [81.9, 82.7, FULL],
        [87.1, 87.9, [2850, 760, 1500]],   // 22.800 para 2027
      ];
      function view(t) {
        let w = Z[0][2];
        for (let i = 1; i < Z.length; i++) {
          const [a, b, v] = Z[i];
          if (t >= b) w = v; else if (t > a) { const u = sm((t - a) / (b - a)), p = w; w = [p[0] + (v[0] - p[0]) * u, p[1] + (v[1] - p[1]) * u, p[2] + (v[2] - p[2]) * u]; break; } else break;
        }
        const s = 1080 / (w[2] * 0.6);
        let tx = 540 - w[0] * 0.6 * s, ty = 440 - w[1] * 0.6 * s;
        const vw = 2166 * s, vh = 1296 * s;
        tx = vw > 1080 ? Math.min(0, Math.max(1080 - vw, tx)) : (1080 - vw) / 2;
        ty = vh > 880 ? Math.min(0, Math.max(880 - vh, ty)) : (880 - vh) / 2;
        return [tx, ty, s];
      }
      // ---------- cara: seguimiento + zoom solo al principio ("quién pudiera...") ----------
      const F = __F__;
      function faceX(t) {
        let x = F[0].x;
        for (let i = 1; i < F.length; i++) { if (t <= F[i].t) { const u = (t - F[i - 1].t) / (F[i].t - F[i - 1].t); x = F[i - 1].x + (F[i].x - F[i - 1].x) * u; break; } x = F[i].x; }
        return Math.max(-(1430 - 1080), Math.min(0, 540 - x));
      }
      // "quién pudiera…": cara a pantalla completa de 5,76 s (pausa) a 8,6 s (corte que ya trae el bruto) → un solo salto en cada lado
      const P = { t: 0 };
      function apply(t) {
        const [tx, ty, s] = view(t);
        gsap.set("#scrw", { x: tx, y: ty, scale: s });
        gsap.set("#track", { x: faceX(t) });
      }
      tl.fromTo(P, { t: 0 }, { t: DUR, duration: DUR, ease: "none", onUpdate: () => apply(P.t) }, 0);
      apply(0);
      // ---------- chips: qué gráfico es y el dato de cada zoom ----------
      const mk = (html, cls, st) => { const w = document.createElement("div"); w.style.cssText = "position:absolute;inset:0;"; const d = document.createElement("div"); d.className = cls; d.style.cssText = st; d.innerHTML = html; w.appendChild(d); $("#chips").appendChild(w); return [w, d]; };
      const show = (html, cls, st, t0, t1) => { const [w, d] = mk(html, cls, st); tl.fromTo(d, { opacity: 0, scale: 0.7, y: 12 }, { opacity: 1, scale: 1, y: 0, duration: 0.35, ease: "back.out(2)" }, t0); tl.set(w, { opacity: 0 }, t1); };
      show("<i>₿</i><b>BITCOIN</b>", "chip", "left:30px;top:880px;", 0.01, 5.76);
      show("<i>₿</i><b>BITCOIN</b>", "chip", "left:30px;top:880px;", 8.6, 46.0);
      show("<i>📈</i><b>S&amp;P 500</b>", "chip", "left:30px;top:880px;", 46.0, 70.8);
      show("<i>💻</i><b>NASDAQ 100</b>", "chip", "left:30px;top:880px;", 70.8, DUR);
      const tag = (txt, t0, t1, green) => show(txt, "tag" + (green ? " green" : ""), "top:1630px;transform:translateX(-50%);", t0, t1);
      tag("Mínimo ciclo pasado · 3.200 $", 4.0, 5.76);
      tag("0,5 Fibonacci ≈ 14.600 $", 22.4, 25.3);
      tag("Mismo punto: 0,5 → zona de suelo", 38.6, 45.6, true);
      tag("Retroceso al 0,5 · 4.800 pts", 56.6, 60.5);
      tag("Impulso hasta 6.170 pts", 67.3, 70.5, true);
      tag("Zona 0,5 de Fibonacci", 78.2, 81.8);
      tag("2027 · retroceso a 22.800 pts", 87.6, DUR);
      // ---------- subtítulos ----------
      const G = __G__;
      G.forEach((g) => {
        const wrap = document.createElement("div"); wrap.className = g.w[0][1] >= 5.7 && g.w[0][1] < 8.55 ? "cw low" : "cw"; const e = document.createElement("div"); e.className = "cg"; wrap.appendChild(e);
        const ws = g.w.map(([t, s, st]) => { const sp = document.createElement("span"); sp.className = "w" + (st ? " " + st : ""); sp.textContent = t; e.appendChild(sp); return [sp, s]; });
        $("#caps").appendChild(wrap);
        tl.fromTo(e, { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: Math.max(0.04, Math.min(0.15, g.e - g.w[0][1] - 0.02)), ease: "power2.out" }, g.w[0][1]);
        tl.set(wrap, { opacity: 0 }, g.e);
        ws.forEach(([sp, s]) => tl.fromTo(sp, { opacity: 0.38 }, { opacity: 1, duration: 0.06 }, s));
      });
      // ---------- CTA ----------
      const C0 = DUR - 2.75, BX = 750, BY = 595, SX = 920;
      tl.fromTo("#ig", { opacity: 0, y: 60, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "back.out(1.8)" }, C0);
      tl.fromTo("#tap", { opacity: 0, x: BX + 120, y: BY + 200 }, { opacity: 1, x: BX - 6, y: BY - 4, duration: 0.3, ease: "power2.inOut" }, C0 + 0.35);
      tl.to("#tap", { scale: 0.82, duration: 0.07, yoyo: true, repeat: 1 }, C0 + 0.72);
      tl.to("#igBtn", { scale: 0.92, duration: 0.07, yoyo: true, repeat: 1 }, C0 + 0.72);
      tl.to("#igBtn .on", { opacity: 1, duration: 0.1 }, C0 + 0.78);
      tl.to("#tap", { x: SX - 6, duration: 0.26, ease: "power2.inOut" }, C0 + 1.0);
      tl.to("#tap", { scale: 0.82, duration: 0.07, yoyo: true, repeat: 1 }, C0 + 1.3);
      tl.to("#igSave", { scale: 0.9, duration: 0.07, yoyo: true, repeat: 1 }, C0 + 1.3);
      tl.to("#bmk", { attr: { fill: "#111" }, duration: 0.1 }, C0 + 1.34);
      tl.set({}, {}, DUR);
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
