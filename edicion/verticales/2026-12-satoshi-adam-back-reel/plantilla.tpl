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
      #track { position: absolute; left: 0; top: -390px; width: 1556px; height: 2766px; }
      #face { position: absolute; left: 0; top: 0; width: 1556px; height: 2766px; }
      #fx { position: absolute; inset: 0; pointer-events: none; }
      .lay { position: absolute; inset: 0; }
      .glass { position: absolute; left: 50%; top: __CARD__px; transform: translateX(-50%); padding: 22px 34px; border-radius: 30px; text-align: center; white-space: nowrap;
        background: linear-gradient(135deg, rgba(255,255,255,0.20), rgba(255,255,255,0.07)); -webkit-backdrop-filter: blur(20px) saturate(1.3) brightness(0.7); backdrop-filter: blur(20px) saturate(1.3) brightness(0.7);
        border: 1.5px solid rgba(255,255,255,0.32); box-shadow: 0 24px 60px rgba(0,0,0,0.45), inset 0 1px 0 rgba(255,255,255,0.35); }
      .glass .k { font-weight: 900; font-size: 64px; color: #fff; line-height: 1.05; letter-spacing: -0.01em; }
      .glass .k em { font-style: normal; color: var(--gold-hi); }
      .glass .k .logo { width: 62px; height: 62px; vertical-align: -9px; margin-right: 14px; filter: drop-shadow(0 4px 10px rgba(0,0,0,0.4)); }
      .glass .k .r { color: #ff7a7e; } .glass .k .gr { color: #6fe0a6; }
      .glass .d { margin-top: 10px; font-weight: 800; font-size: 34px; color: #f0e6d0; }
      #tw { position: absolute; left: 130px; top: __TWTOP__px; width: 820px; border-radius: 26px; overflow: hidden; box-shadow: 0 26px 70px rgba(0,0,0,0.65); border: 2px solid rgba(255,255,255,0.18); }
      #tw img { display: block; width: 820px; }
      .hl { position: absolute; background: rgba(255,214,64,0.38); border-radius: 6px; transform-origin: 0 50%; mix-blend-mode: screen; }
      .hl.red { background: rgba(255,60,60,0.55); }
      .ul { position: absolute; height: 5px; background: #ffd640; border-radius: 3px; transform-origin: 0 50%; box-shadow: 0 0 12px rgba(255,214,64,0.8); }
      /* subtítulos a la altura del pecho; bajan mientras está el tweet */
      #caps { position: absolute; inset: 0; pointer-events: none; }
      .cw { position: absolute; left: 60px; right: 60px; top: __CAP__px; display: flex; justify-content: center; }
      .cw.low { top: __CAPLOW__px; }
      .cg { display: flex; flex-wrap: nowrap; justify-content: center; align-items: baseline; gap: 0 18px; }
      .w { position: relative; display: inline-block; font-weight: 800; font-size: 70px; line-height: 1.14; color: #fff; opacity: 0.4; white-space: nowrap;
        text-shadow: 0 4px 0 rgba(0,0,0,0.35), 0 6px 26px rgba(0,0,0,0.75); }
      .w.s { margin: 0 4px; font-family: "InstrumentSerif", serif; font-style: italic; font-weight: 400; font-size: 90px; color: #f6e6b8; }
      .w.g { color: var(--gold-hi); } .w.up { color: #6fe0a6; } .w.dn { color: #ff7a7e; }
      .w.b { padding: 0 18px; border-radius: 14px; font-weight: 900; color: #1a1408; text-shadow: none; background: linear-gradient(180deg, var(--gold-hi), var(--gold)); }
      #ig { position: absolute; left: 90px; right: 90px; top: 1560px; height: 150px; border-radius: 34px; background: #ffffff; opacity: 0;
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
      <div id="track"><video id="face" class="clip" data-start="0" data-duration="__DUR__" data-track-index="0" src="assets/face.mp4" muted playsinline></video></div>
      <div id="fx" class="clip" data-start="0" data-duration="__DUR__" data-track-index="1"></div>
      <div id="caps" class="clip" data-start="0" data-duration="__DUR__" data-track-index="2"></div>
      <div id="cta" class="clip" data-start="0" data-duration="__DUR__" data-track-index="3" style="position:absolute;inset:0;">
        <div id="ig"><img src="assets/perfil.png" alt="" /><div id="igName">@TheCryptons_</div><div id="igBtn">Seguir<div class="on">Siguiendo</div></div>
          <div id="igSave"><svg viewBox="0 0 24 24"><path id="bmk" d="M6 3h12v18l-6-4.5L6 21z" fill="none" stroke="#111" stroke-width="2" stroke-linejoin="round"/></svg></div></div>
        <svg id="tap" viewBox="0 0 24 24"><path d="M3 2l17 9.5-7.4 1.6L9.4 20z" fill="#fff" stroke="#111" stroke-width="1.4" stroke-linejoin="round"/></svg>
      </div>
    </div>
    <script>
      const DUR = __DUR__;
      const $ = (s) => document.querySelector(s);
      const tl = gsap.timeline({ paused: true });
      // ---------- seguimiento de cara (ventana 1080 sobre 1556) ----------
      const F = __F__;
      function faceX(t) {
        let x = F[0].x;
        for (let i = 1; i < F.length; i++) { if (t <= F[i].t) { const u = (t - F[i - 1].t) / (F[i].t - F[i - 1].t); x = F[i - 1].x + (F[i].x - F[i - 1].x) * u; break; } x = F[i].x; }
        return Math.max(-(1556 - 1080), Math.min(0, 540 - x));
      }
      const P = { t: 0 };
      tl.fromTo(P, { t: 0 }, { t: DUR, duration: DUR, ease: "none", onUpdate: () => gsap.set("#track", { x: faceX(P.t) }) }, 0);
      gsap.set("#track", { x: faceX(0) });
      // ---------- tarjetas de cristal (debajo de la barbilla) ----------
      const lay = (html) => { const w = document.createElement("div"); w.className = "lay"; w.innerHTML = html; $("#fx").appendChild(w); return w; };
      const card = (k, d, t0, t1) => {
        const w = lay(`<div class="glass"><div class="k">${k}</div>${d ? `<div class="d">${d}</div>` : ""}</div>`); const c = w.firstChild;
        tl.fromTo(c, { opacity: 0, y: 30, scale: 0.92 }, { opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "back.out(1.8)" }, t0);
        tl.set(w, { opacity: 0 }, t1); return c;
      };
      card("<img class='logo' src='assets/btc.png'>+1 MILLÓN <em>DE BTC</em>", "+50.000 M$ sin moverse desde sus inicios", 1.56, 8.08);
      card("ADAM <em>BACK</em>", "de los primeros en hablar con Satoshi", 8.08, 12.35);
      card("MOVER <span class='r'>≠</span> VENDER", "🛡️ sería protegerlas del ataque cuántico", 26.16, 32.28);
      card("<span class='r'>😨 MIEDO:</span> QUE VENDA", "lo que siempre ha temido el mercado", 32.28, 35.8);
      card("<span class='gr'>🛡️ SI LAS PROTEGE…</span>", "la lectura cambia por completo", 36.9, 42.68);
      // ---------- tweet de Adam Back con subrayados ----------
      const TW0 = 12.4, TW1 = 26.0, K = 820 / 593;
      const tw = lay(`<div id="tw"><img src="assets/tweet_adam.png"></div>`); const box = tw.firstChild;
      const hl = (x0, y0, x1, y1, t, red) => { const d = document.createElement("div"); d.className = red ? "hl red" : "hl"; d.style.cssText = `left:${x0 * K - 4}px;top:${y0 * K - 3}px;width:${(x1 - x0) * K + 8}px;height:${(y1 - y0) * K + 6}px;`; box.appendChild(d);
        tl.fromTo(d, { scaleX: 0 }, { scaleX: 1, duration: 0.45, ease: "power2.out" }, t); };
      tl.fromTo(box, { opacity: 0, y: 40, scale: 0.94 }, { opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "power3.out" }, TW0);
      tl.set(tw, { opacity: 0 }, TW1);
      hl(62, 31, 482, 47, 13.5, true); // la pregunta: What do you guys think ... Satoshi's coins?
      hl(14, 212, 282, 233, 17.9);    // i think he'll move them :) let's see...
      hl(119, 260, 366, 281, 21.8);   // he's dead, or burned his keys
      hl(116, 283, 250, 303, 24.6);   // pure speculation
      // ---------- subtítulos ----------
      const G = __G__;
      G.forEach((g) => {
        const wrap = document.createElement("div"); wrap.className = g.w[0][1] >= TW0 - 0.05 && g.w[0][1] < TW1 ? "cw low" : "cw"; const e = document.createElement("div"); e.className = "cg"; wrap.appendChild(e);
        const ws = g.w.map(([t, s, st]) => { const sp = document.createElement("span"); sp.className = "w" + (st ? " " + st : ""); sp.textContent = t; e.appendChild(sp); return [sp, s]; });
        $("#caps").appendChild(wrap);
        tl.fromTo(e, { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: Math.max(0.04, Math.min(0.15, g.e - g.w[0][1] - 0.02)), ease: "power2.out" }, g.w[0][1]);
        tl.set(wrap, { opacity: 0 }, g.e);
        ws.forEach(([sp, s]) => tl.fromTo(sp, { opacity: 0.4 }, { opacity: 1, duration: 0.06 }, s));
      });
      // ---------- CTA ----------
      const C0 = DUR - 2.75, BX = 750, BY = 1635, SX = 920;
      tl.fromTo("#ig", { opacity: 0, y: 60, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "back.out(1.8)" }, C0);
      tl.fromTo("#tap", { opacity: 0, x: BX + 120, y: BY + 160 }, { opacity: 1, x: BX - 6, y: BY - 4, duration: 0.3, ease: "power2.inOut" }, C0 + 0.35);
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
