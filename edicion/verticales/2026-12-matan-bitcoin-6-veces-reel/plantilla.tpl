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
      @font-face { font-family: "Serif"; font-style: italic; src: url(assets/fonts/instrument-serif-latin-400-italic.woff2) format("woff2"); }
      :root { --gold: #c9a54c; --gold-hi: #f0d488; }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1080px; height: 1920px; overflow: hidden; background: #0b0a08; }
      #root { position: relative; width: 1080px; height: 1920px; overflow: hidden; font-family: "Inter", sans-serif; background: #0b0a08; }
      .clip { position: absolute; }
      /* cara: ventana 1080x1000, vídeo de 1508x1000 que se desplaza siguiendo la cara */
      #fwin { position: absolute; left: 0; top: 0; width: 1080px; height: 1000px; overflow: hidden; }
      #track { position: absolute; left: 0; top: 0; width: 1508px; height: 1000px; }
      #face { position: absolute; left: 0; top: 0; width: 1508px; height: 1000px; }
      #facez { position: absolute; left: 0; top: -70px; width: 1080px; height: 1148px; }
      /* gráfico de TradingView abajo, con aire encima */
      #chart { position: absolute; left: 0; top: 1190px; width: 1080px; height: 520px; }
      /* contador */
      /* columna de 6 calaveras */
      #sks { position: absolute; left: 56px; top: 220px; width: 84px; }
      .sk { position: relative; width: 84px; height: 84px; margin-bottom: 12px; }
      .sk svg { position: absolute; inset: 0; width: 84px; height: 84px; overflow: visible; }
      .sk .ghost { opacity: 1; }
      .sk .live { filter: drop-shadow(0 0 14px rgba(255,90,90,0.55)) drop-shadow(0 6px 10px rgba(0,0,0,0.6)); }
      .sk .strike { position: absolute; left: 9px; top: 69px; width: 92px; height: 10px; border-radius: 5px; background: #4ee08f;
        transform: rotate(-43deg) scaleX(0); transform-origin: 0 50%; box-shadow: 0 0 14px rgba(78,224,143,0.8), 0 3px 6px rgba(0,0,0,0.5); }
      /* subtítulos entre la cara y el gráfico */
      #caps { position: absolute; inset: 0; pointer-events: none; }
      .cw { position: absolute; left: 60px; right: 60px; top: 1000px; height: 190px; display: flex; align-items: center; justify-content: center; }
      .cg { display: flex; flex-wrap: nowrap; justify-content: center; align-items: baseline; gap: 0 18px; text-align: center; }
      .w { position: relative; display: inline-block; font-weight: 800; font-size: 66px; line-height: 1.14; letter-spacing: -0.01em; color: #fff; opacity: 0.38; white-space: nowrap; }
      .w.s { margin: 0 4px; font-family: "Serif", serif; font-style: italic; font-weight: 400; font-size: 84px; color: #f6e6b8; letter-spacing: 0; }
      .w.g { color: var(--gold-hi); }
      .w.up { color: #6fe0a6; }
      .w.dn { color: #ff7a7e; }
      .w.b { padding: 0 18px; border-radius: 14px; font-weight: 900; color: #1a1408; background: linear-gradient(180deg, var(--gold-hi), var(--gold)); }
      .w.u .ul { position: absolute; left: 0; right: 0; bottom: -2px; height: 10px; border-radius: 6px; background: var(--gold); transform-origin: 0 50%; }
      /* pastilla de Instagram */
      #ig { position: absolute; left: 90px; right: 90px; top: 790px; height: 150px; border-radius: 34px; background: #ffffff; opacity: 0;
        display: flex; align-items: center; padding: 0 26px; gap: 24px; box-shadow: 0 24px 60px rgba(0,0,0,0.55); }
      #ig img { width: 104px; height: 104px; border-radius: 50%; object-fit: cover; flex: none; box-shadow: 0 0 0 4px #fff, 0 0 0 7px #d62976; }
      #igName { flex: 1; font-weight: 800; font-size: 40px; color: #111; letter-spacing: -0.01em; white-space: nowrap; }
      #igName span { display: inline-block; }
      #igBtn { position: relative; flex: none; width: 220px; height: 88px; border-radius: 18px; background: #0095f6; color: #fff; font-weight: 800; font-size: 38px; display: flex; align-items: center; justify-content: center; }
      #igBtn .on { position: absolute; inset: 0; border-radius: 18px; background: #efefef; color: #111; display: flex; align-items: center; justify-content: center; opacity: 0; }
      #igSave { position: relative; flex: none; width: 88px; height: 88px; border-radius: 18px; background: #efefef; display: flex; align-items: center; justify-content: center; margin-left: -8px; }
      #igSave svg { width: 46px; height: 46px; }
      #tap { position: absolute; width: 70px; height: 70px; left: 0; top: 0; opacity: 0; filter: drop-shadow(0 6px 10px rgba(0,0,0,0.6)); }
      #ripple { position: absolute; width: 60px; height: 60px; border-radius: 50%; border: 5px solid rgba(255,255,255,0.9); left: 0; top: 0; opacity: 0; }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="__DUR__" data-width="1080" data-height="1920">
      <div id="fwin"><div id="track"><video id="face" class="clip" data-start="0" data-duration="__DUR__" data-track-index="0" src="assets/face.mp4" muted playsinline></video></div></div>
      <div id="fwin2" style="position:absolute;left:0;top:0;width:1080px;height:1000px;overflow:hidden;">
        <video id="facez" class="clip" data-start="3.2" data-duration="1.867" data-media-start="0" data-track-index="1" src="assets/facez.mp4" muted playsinline></video>
      </div>
      <video id="chart" class="clip" data-start="0" data-duration="__DUR__" data-track-index="2" src="assets/chart.mp4" muted playsinline></video>
      <div id="sks" class="clip" data-start="0" data-duration="__DUR__" data-track-index="4"></div>
      <div id="caps" class="clip" data-start="0" data-duration="__DUR__" data-track-index="5"></div>
      <div id="pCta" class="clip" data-start="111.33" data-duration="2.75" data-track-index="6">
        <div id="ig">
          <img src="assets/perfil.png" alt="" />
          <div id="igName"></div>
          <div id="igBtn">Seguir<div class="on">Siguiendo</div></div>
          <div id="igSave"><svg viewBox="0 0 24 24"><path id="bmk" d="M6 3h12v18l-6-4.5L6 21z" fill="none" stroke="#111" stroke-width="2" stroke-linejoin="round"/></svg></div>
        </div>
        <div id="ripple"></div>
        <svg id="tap" viewBox="0 0 24 24"><path d="M3 2l17 9.5-7.4 1.6L9.4 20z" fill="#fff" stroke="#111" stroke-width="1.4" stroke-linejoin="round"/></svg>
      </div>
    </div>
    <script>
      const $ = (s) => document.querySelector(s);
      const $$ = (s) => Array.from(document.querySelectorAll(s));
      const DUR = __DUR__;
      const tl = gsap.timeline({ paused: true });
      // ---------- seguimiento de cara (ventana de 1080 sobre vídeo de 1508) ----------
      const F = __F__;
      const off = (x) => Math.max(-(1508 - 1080), Math.min(0, 540 - x));
      F.forEach((f, i) => {
        if (i === 0) tl.set("#track", { x: off(f.x) }, 0);
        else tl.to("#track", { x: off(f.x), duration: f.t - F[i - 1].t, ease: "none" }, F[i - 1].t);
      });
      // ---------- 6 calaveras: aparece en cada "muerte", se tacha cuando Bitcoin se recupera ----------
      const SKULL = (fill, stroke) => `<svg viewBox="0 0 64 64"><defs><mask id="m${Math.random().toString(36).slice(2)}"></mask></defs>
        <path fill="${fill}" stroke="${stroke}" stroke-width="2.5" fill-rule="evenodd" d="M32 4C17 4 7 14.5 7 28c0 8.2 4 14.6 10 17.6V53c0 3.3 2.2 6 5 6h20c2.8 0 5-2.7 5-6v-7.4c6-3 10-9.4 10-17.6C57 14.5 47 4 32 4Z
        M21.5 23c4.4 0 7.5 3.4 7.5 7.6s-3.1 6.9-7.5 6.9S14 34.8 14 30.6 17.1 23 21.5 23Z M42.5 23c4.4 0 7.5 3.4 7.5 7.6s-3.1 6.9-7.5 6.9S35 34.8 35 30.6 38.1 23 42.5 23Z
        M32 39.5l-4.2 7.5h8.4Z M25 51.5h2.6V59H25Z M30.7 51.5h2.6V59h-2.6Z M36.4 51.5H39V59h-2.6Z"/></svg>`;
      const DEATHS = [11.06, 29.8, 41.32, 51.58, 69.3, 87.64];
      const RECOV = [13.44, 33.92, 48.72, 61.78, 80.0, null];   // la 6ª (la de ahora) aún no se ha tachado
      DEATHS.forEach((t, i) => {
        const d = document.createElement("div"); d.className = "sk";
        d.innerHTML = `<div class="ghost">${SKULL("rgba(255,255,255,0.10)", "rgba(255,255,255,0.45)")}</div><div class="lw"><div class="live">${SKULL("#f4ede4", "#f4ede4")}</div></div><div class="strike"></div>`;
        $("#sks").appendChild(d);
        tl.fromTo(d.querySelector(".live"), { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.2)" }, t);
        if (RECOV[i] != null) {
          tl.fromTo(d.querySelector(".strike"), { scaleX: 0, rotate: -43 }, { scaleX: 1, rotate: -43, duration: 0.3, ease: "power2.out" }, RECOV[i]);
          tl.fromTo(d.querySelector(".lw"), { opacity: 1 }, { opacity: 0.45, duration: 0.3 }, RECOV[i] + 0.15);
        }
      });
      // ---------- subtítulos ----------
      const G = __G__;
      const groups = G.map((g) => {
        const wrap = document.createElement("div"); wrap.className = "cw";
        const e = document.createElement("div"); e.className = "cg"; wrap.appendChild(e);
        const ws = g.w.map(([t, s, st]) => {
          const sp = document.createElement("span"); sp.className = "w" + (st ? " " + st : ""); sp.textContent = t;
          if (st === "u") { const u = document.createElement("span"); u.className = "ul"; sp.appendChild(u); }
          e.appendChild(sp); return { el: sp, s, st };
        });
        $("#caps").appendChild(wrap); return { wrap, el: e, s: g.w[0][1], e: g.e, ws };
      });
      gsap.set(".w.u .ul", { scaleX: 0 });
      groups.forEach((g) => {
        tl.fromTo(g.el, { opacity: 0, y: 18 }, { opacity: 1, y: 0, duration: Math.max(0.04, Math.min(0.15, g.e - g.s - 0.02)), ease: "power2.out" }, g.s);
        tl.set(g.wrap, { opacity: 0 }, g.e);
        g.ws.forEach((w) => {
          tl.fromTo(w.el, { opacity: 0.38 }, { opacity: 1, duration: 0.06 }, w.s);
          if (w.st === "u") tl.to(w.el.querySelector(".ul"), { scaleX: 1, duration: 0.25, ease: "power2.out" }, w.s);
        });
      });
      // ---------- CTA ----------
      const C0 = DUR - 2.75;
      "@TheCryptons_".split("").forEach((ch) => { const sp = document.createElement("span"); sp.textContent = ch; $("#igName").appendChild(sp); });
      tl.fromTo("#ig", { opacity: 0, y: 80, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "back.out(1.8)" }, C0);
      $$("#igName span").forEach((sp, i) => tl.fromTo(sp, { opacity: 0, y: -26 }, { opacity: 1, y: 0, duration: 0.2, ease: "back.out(3)" }, C0 + 0.12 + i * 0.016));
      const BX = 750, BY = 865, SX = 920;
      tl.fromTo("#tap", { opacity: 0, x: BX + 120, y: BY + 220 }, { opacity: 1, x: BX - 6, y: BY - 4, duration: 0.32, ease: "power2.inOut" }, C0 + 0.35);
      tl.to("#tap", { scale: 0.82, duration: 0.07, yoyo: true, repeat: 1 }, C0 + 0.72);
      tl.to("#igBtn", { scale: 0.92, duration: 0.07, yoyo: true, repeat: 1 }, C0 + 0.72);
      tl.fromTo("#ripple", { opacity: 1, x: BX - 30, y: BY - 30, scale: 0.4 }, { opacity: 0, scale: 2.4, duration: 0.5, ease: "power2.out" }, C0 + 0.74);
      tl.to("#igBtn .on", { opacity: 1, duration: 0.1 }, C0 + 0.78);
      tl.to("#tap", { x: SX - 6, duration: 0.28, ease: "power2.inOut" }, C0 + 1.02);
      tl.to("#tap", { scale: 0.82, duration: 0.07, yoyo: true, repeat: 1 }, C0 + 1.32);
      tl.to("#igSave", { scale: 0.9, duration: 0.07, yoyo: true, repeat: 1 }, C0 + 1.32);
      tl.fromTo("#ripple", { opacity: 1, x: SX - 30, y: BY - 30, scale: 0.4 }, { opacity: 0, scale: 2.2, duration: 0.5, ease: "power2.out", immediateRender: false }, C0 + 1.34);
      tl.to("#bmk", { attr: { fill: "#111" }, duration: 0.1 }, C0 + 1.36);
      tl.to("#tap", { opacity: 0, duration: 0.3 }, C0 + 1.7);
      tl.set({}, {}, DUR);
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
