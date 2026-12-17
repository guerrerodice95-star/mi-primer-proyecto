<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <style>
      @font-face { font-family: "Inter"; font-weight: 800; src: url(assets/fonts/inter-latin-800-normal.woff2) format("woff2"); }
      @font-face { font-family: "Inter"; font-weight: 900; src: url(assets/fonts/inter-latin-900-normal.woff2) format("woff2"); }
      @font-face { font-family: "Anton"; src: url(assets/fonts/anton-latin-400-normal.woff2) format("woff2"); }
      @font-face { font-family: "InstrumentSerif"; font-style: italic; src: url(assets/fonts/instrument-serif-latin-400-italic.woff2) format("woff2"); }
      :root { --gold: #c9a54c; --gold-hi: #f0d488; }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1080px; height: 1920px; overflow: hidden; background: #070605; }
      #root { position: relative; width: 1080px; height: 1920px; overflow: hidden; font-family: "Inter", sans-serif; background: #070605; }
      #bg { position: absolute; left: 0; top: 0; width: 1080px; height: 900px; background: radial-gradient(ellipse 70% 60% at 50% 42%, #2c2520 0%, #15110e 50%, #060504 100%); }
      #glow { position: absolute; left: 0; top: 0; width: 1080px; height: 900px; background: radial-gradient(ellipse 34% 30% at 50% 36%, rgba(240,212,136,0.16), transparent 70%); }
      #grain { position: absolute; left: 0; top: 0; width: 1080px; height: 900px; background-image: url(assets/grano.png); background-size: 512px 512px; opacity: 0.07; mix-blend-mode: screen; }
      #cam { position: absolute; left: 0; top: 880px; width: 1080px; height: 1040px; }
      #line { position: absolute; left: 0; top: 876px; width: 1080px; height: 4px; background: linear-gradient(90deg, transparent, var(--gold-hi), transparent); box-shadow: 0 0 24px rgba(240,212,136,0.7); }
      /* rótulo fijo + contador */
      #hook { position: absolute; left: 50%; top: 128px; transform: translateX(-50%); display: flex; align-items: center; gap: 14px; padding: 12px 14px 12px 26px; border-radius: 999px; white-space: nowrap;
        background: rgba(18,14,10,0.9); border: 2px solid rgba(201,165,76,0.7); box-shadow: 0 12px 30px rgba(0,0,0,0.5); }
      #hook b { font-weight: 900; font-size: 32px; color: #fff; letter-spacing: 0.01em; }
      #hook b em { font-style: normal; color: var(--gold-hi); }
      #cnt { position: relative; width: 92px; height: 50px; }
      .n { position: absolute; inset: 0; }
      .n span { position: absolute; inset: 0; border-radius: 999px; background: linear-gradient(180deg, var(--gold-hi), var(--gold)); color: #1a1408; font-weight: 900; font-size: 30px; display: flex; align-items: center; justify-content: center; opacity: 0; }
      /* medalla 3D */
      .q { position: absolute; left: 0; top: 0; width: 1080px; height: 880px; }
      .coin { position: absolute; left: 50%; top: 196px; width: 280px; height: 280px; margin-left: -140px; perspective: 1000px; }
      .flip { position: absolute; inset: 0; transform-style: preserve-3d; }
      .face { position: absolute; inset: 0; border-radius: 50%; backface-visibility: hidden; -webkit-backface-visibility: hidden; display: flex; align-items: center; justify-content: center; }
      .front { background: radial-gradient(circle at 35% 30%, #5b5148 0%, #1d1915 62%, #0d0b09 100%);
        box-shadow: inset 0 0 0 10px #b48a36, inset 0 0 0 14px #5c4515, inset 0 0 40px rgba(0,0,0,0.8), 0 18px 40px rgba(0,0,0,0.7), 0 0 50px rgba(240,212,136,0.25); }
      .front span { font-family: "Anton"; font-size: 150px; line-height: 1; background: linear-gradient(180deg, #fff1bf, #d6a640 60%, #8a6220); -webkit-background-clip: text; background-clip: text; color: transparent; }
      .back { transform: rotateY(180deg); background: radial-gradient(circle at 34% 28%, #fff4cc 0%, #f2cd66 24%, #c3902f 58%, #7c5416 100%);
        box-shadow: inset 0 0 0 9px #e8c063, inset 0 0 0 13px #8a6220, inset 0 -14px 30px rgba(90,55,10,0.6), 0 18px 44px rgba(0,0,0,0.7), 0 0 70px rgba(240,212,136,0.55); }
      .back span { font-family: "Anton"; font-size: 108px; line-height: 1; letter-spacing: 0.02em; color: #5e3f0d; text-shadow: 0 2px 0 #ffeeb0, 0 -2px 0 rgba(60,35,5,0.6); }
      .back span.s3 { font-size: 88px; }
      .back img { position: absolute; left: 13px; top: 13px; width: calc(100% - 26px); height: calc(100% - 26px); border-radius: 50%; object-fit: cover; }
      .back .ring { position: absolute; inset: 0; border-radius: 50%; box-shadow: inset 0 0 0 13px #d9ae4f, inset 0 0 0 16px #7a5418, inset 0 0 26px 16px rgba(0,0,0,0.45); pointer-events: none; }
      .badge { position: absolute; right: -6px; bottom: 4px; width: 86px; height: 86px; border-radius: 50%; background: #15110d; border: 4px solid var(--gold-hi);
        display: flex; align-items: center; justify-content: center; font-size: 46px; box-shadow: 0 8px 20px rgba(0,0,0,0.6); transform: rotateY(180deg); backface-visibility: hidden; -webkit-backface-visibility: hidden; }
      .shine { position: absolute; inset: 0; border-radius: 50%; overflow: hidden; pointer-events: none; }
      .shine i { position: absolute; top: -20%; left: -60%; width: 40%; height: 140%; background: linear-gradient(90deg, transparent, rgba(255,255,255,0.55), transparent); transform: rotate(20deg); }
      /* frase y firma */
      .qtw { position: absolute; left: 60px; right: 60px; top: 500px; height: 340px; display: flex; align-items: center; justify-content: center; }
      .qt { text-align: center; font-family: "InstrumentSerif", serif; font-style: italic; font-size: 70px; line-height: 1.12; color: #f6f1ea; }
      .qt.long { font-size: 60px; }
      .w { display: inline-block; white-space: nowrap; margin: 0 0.1em; }
      .w > span { display: inline-block; opacity: 0; }
      .w i { font-style: normal; }
      .who { position: absolute; left: 40px; right: 40px; top: 520px; display: flex; flex-direction: column; align-items: center; opacity: 0; }
      .nm { font-family: "Anton"; font-size: 84px; line-height: 1.02; color: #fff; text-align: center; letter-spacing: 0.02em; text-shadow: 0 6px 0 rgba(0,0,0,0.6), 0 0 30px rgba(0,0,0,0.7); }
      .rl { margin-top: 22px; display: flex; align-items: center; gap: 14px; padding: 12px 28px 12px 18px; border-radius: 999px; background: rgba(18,14,10,0.9); border: 2px solid rgba(201,165,76,0.7); white-space: nowrap; }
      .rl em { font-style: normal; font-size: 40px; } .rl b { font-weight: 800; font-size: 34px; color: #eadcbc; }
      /* final */
      #end { position: absolute; left: 0; top: 0; width: 1080px; height: 880px; }
      #endT { position: absolute; left: 40px; right: 40px; top: 210px; text-align: center; font-family: "Anton"; font-size: 132px; line-height: 1; color: #fff; text-shadow: 0 8px 0 rgba(0,0,0,0.6); }
      #endT .g { text-shadow: none; filter: drop-shadow(0 8px 0 rgba(0,0,0,0.6)); background: linear-gradient(180deg, #fff6d6, #f0c95a 55%, #c08a2c); -webkit-background-clip: text; background-clip: text; color: transparent; }
      #endT span { display: inline-block; opacity: 0; }
      #endC { position: absolute; left: 50%; top: 505px; transform: translateX(-50%); display: flex; align-items: center; gap: 14px; padding: 14px 30px 14px 20px; border-radius: 999px; white-space: nowrap;
        background: rgba(18,14,10,0.92); border: 2px solid rgba(201,165,76,0.75); opacity: 0; }
      #endC em { font-style: normal; font-size: 46px; } #endC b { font-weight: 900; font-size: 40px; color: #fff; }
      #ig { position: absolute; left: 90px; right: 90px; top: 640px; height: 150px; border-radius: 34px; background: #ffffff; opacity: 0;
        display: flex; align-items: center; padding: 0 26px; gap: 24px; box-shadow: 0 24px 60px rgba(0,0,0,0.55); }
      #ig img { width: 104px; height: 104px; border-radius: 50%; object-fit: cover; flex: none; box-shadow: 0 0 0 4px #fff, 0 0 0 7px #d62976; }
      #igName { flex: 1; font-weight: 800; font-size: 40px; color: #111; letter-spacing: -0.01em; white-space: nowrap; }
      #igBtn { position: relative; flex: none; width: 220px; height: 88px; border-radius: 18px; background: #0095f6; color: #fff; font-weight: 800; font-size: 38px; display: flex; align-items: center; justify-content: center; }
      #igBtn .on { position: absolute; inset: 0; border-radius: 18px; background: #efefef; color: #111; display: flex; align-items: center; justify-content: center; opacity: 0; }
      #igSave { position: relative; flex: none; width: 88px; height: 88px; border-radius: 18px; background: #efefef; display: flex; align-items: center; justify-content: center; margin-left: -8px; }
      #igSave svg { width: 46px; height: 46px; }
      #tap { position: absolute; width: 70px; height: 70px; left: 0; top: 0; opacity: 0; filter: drop-shadow(0 6px 10px rgba(0,0,0,0.6)); }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="__DUR__" data-width="1080" data-height="1920">
      <div id="bg" class="clip" data-start="0" data-duration="__DUR__" data-track-index="0"></div>
      <div id="glow" class="clip" data-start="0" data-duration="__DUR__" data-track-index="1"></div>
      <video id="cam" class="clip" data-start="0" data-duration="__DUR__" data-track-index="2" src="assets/cam.mp4" muted playsinline></video>
      <div id="qs" class="clip" data-start="0" data-duration="__DUR__" data-track-index="3" style="position:absolute;inset:0;"></div>
      <div id="grain" class="clip" data-start="0" data-duration="__DUR__" data-track-index="4"></div>
      <div id="line" class="clip" data-start="0" data-duration="__DUR__" data-track-index="5"></div>
      <div id="hookW" class="clip" data-start="0" data-duration="__DUR__" data-track-index="6" style="position:absolute;inset:0;">
        <div id="hook"><b>⚠️ 7 GIGANTES AVISAN SOBRE <em>2027</em></b><div id="cnt"></div></div>
      </div>
      <div id="end" class="clip" data-start="0" data-duration="__DUR__" data-track-index="7">
        <div id="endT"></div>
        <div id="endC"><em>💬</em><b>Te leo en comentarios</b></div>
        <div id="ig"><img src="assets/perfil.png" alt="" /><div id="igName">@TheCryptons_</div><div id="igBtn">Seguir<div class="on">Siguiendo</div></div>
          <div id="igSave"><svg viewBox="0 0 24 24"><path id="bmk" d="M6 3h12v18l-6-4.5L6 21z" fill="none" stroke="#111" stroke-width="2" stroke-linejoin="round"/></svg></div></div>
        <svg id="tap" viewBox="0 0 24 24"><path d="M3 2l17 9.5-7.4 1.6L9.4 20z" fill="#fff" stroke="#111" stroke-width="1.4" stroke-linejoin="round"/></svg>
      </div>
    </div>
    <script>
      const DUR = __DUR__;
      const L = __L__;
      const $ = (s, r) => (r || document).querySelector(s);
      const tl = gsap.timeline({ paused: true });
      tl.fromTo("#grain", { backgroundPosition: "0px 0px" }, { backgroundPosition: `${Math.round(DUR * 12) * 173}px ${Math.round(DUR * 12) * 97}px`, duration: DUR, ease: `steps(${Math.round(DUR * 12)})` }, 0);
      tl.fromTo("#glow", { opacity: 0.6 }, { opacity: 1, duration: 2.6, ease: "sine.inOut", yoyo: true, repeat: Math.ceil(DUR / 2.6) }, 0);
      const Q = L.filter((q) => q.who), E = L[L.length - 1];
      const PH = ["SD", "PTJ", "MB", "RD", "LC", "JK"];  // fotos reales en la medalla (CE es una empresa: iniciales)
      // contador 1/7 … 7/7 (cada número entra con su frase; sale con el contenedor)
      Q.forEach((q, i) => {
        const n = document.createElement("div"); n.className = "n"; n.innerHTML = `<span>${i + 1}/7</span>`; $("#cnt").appendChild(n);
        if (i > 0) tl.fromTo(n.querySelector("span"), { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.5)" }, q.t); else n.querySelector("span").style.opacity = 1;
        tl.set(n, { opacity: 0 }, i + 1 < Q.length ? Q[i + 1].t : E.t);
      });
      // primer fotograma ya completo (portada del reel): rótulo y medalla visibles desde el inicio
      tl.set("#hookW", { opacity: 0 }, E.t);
      // citas: medalla con "?" → gira y revela quién es
      Q.forEach((q, i) => {
        const [ini, name, emo, role] = q.who;
        const w = document.createElement("div"); w.className = "q";
        w.innerHTML = `<div class="coin"><div class="flip"><div class="face front"><span>?</span></div>
            <div class="face back">${PH.includes(ini) ? `<img src="assets/foto_${ini}.png"><div class="ring"></div>` : `<span class="${ini.length > 2 ? "s3" : ""}">${ini}</span>`}<div class="shine"><i></i></div></div><div class="badge">${emo}</div></div></div>
          <div class="qtw"><div class="qt${q.words.length > 12 ? " long" : ""}"></div></div>
          <div class="who"><div class="nm">${name}</div><div class="rl"><em>${emo}</em><b>${role}</b></div></div>`;
        const qt = w.querySelector(".qt"); const spans = [];
        q.words.forEach(([t, s]) => { if (!t) return; const o = document.createElement("span"); o.className = "w"; const sp = document.createElement("span"); sp.innerHTML = t; o.appendChild(sp); qt.appendChild(o); qt.appendChild(document.createTextNode(" ")); spans.push([sp, s]); });
        $("#qs").appendChild(w);
        const out = i + 1 < Q.length ? Q[i + 1].t : E.t;
        if (i > 0) tl.fromTo(w.querySelector(".coin"), { opacity: 0, scale: 0.6, y: 30 }, { opacity: 1, scale: 1, y: 0, duration: 0.4, ease: "back.out(1.8)" }, q.t - 0.05);
        spans.forEach(([sp, s]) => tl.fromTo(sp, { opacity: 0, y: 14, filter: "blur(10px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.45, ease: "power2.out" }, s - 0.05));
        tl.fromTo(w.querySelector(".qtw"), { opacity: 1 }, { opacity: 0, duration: 0.2 }, q.name);
        tl.fromTo(w.querySelector(".flip"), { rotationY: 0 }, { rotationY: 180, duration: 0.6, ease: "back.out(1.4)" }, q.name);
        tl.fromTo(w.querySelector(".shine i"), { x: 0 }, { x: 580, duration: 0.7, ease: "power2.inOut" }, q.name + 0.45);
        tl.fromTo(w.querySelector(".who"), { opacity: 0, scale: 1.15 }, { opacity: 1, scale: 1, duration: 0.45, ease: "power3.out" }, q.name + 0.15);
        tl.fromTo(w, { opacity: 1 }, { opacity: 0, duration: 0.18 }, out - 0.18);
      });
      // final: "¿Y TÚ QUÉ OPINAS?" + comentarios + seguir
      ["¿Y", "TÚ", "QUÉ", "OPINAS?"].forEach((t, k) => { const s = document.createElement("span"); s.textContent = t + (k < 3 ? "\u00a0" : ""); if (k === 3) s.className = "g"; $("#endT").appendChild(s); if (k === 1) $("#endT").appendChild(document.createElement("br")); });
      const ew = E.words; const at = [ew[0][1], ew[1][1], ew[2][1], ew[3][1]];
      document.querySelectorAll("#endT span").forEach((s, k) => tl.fromTo(s, { opacity: 0, y: 30, scale: 0.8 }, { opacity: 1, y: 0, scale: 1, duration: 0.3, ease: "back.out(2)" }, at[k] - 0.03));
      tl.fromTo("#endC", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.35, ease: "power2.out" }, ew[4][1] - 0.05);
      const C0 = ew[6][1];
      tl.fromTo("#ig", { opacity: 0, y: 60, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "back.out(1.8)" }, C0);
      const BX = 750, BY = 715, SX = 920;
      tl.fromTo("#tap", { opacity: 0, x: BX + 120, y: BY + 200 }, { opacity: 1, x: BX - 6, y: BY - 4, duration: 0.3, ease: "power2.inOut" }, C0 + 0.3);
      tl.to("#tap", { scale: 0.82, duration: 0.07, yoyo: true, repeat: 1 }, C0 + 0.62);
      tl.to("#igBtn", { scale: 0.92, duration: 0.07, yoyo: true, repeat: 1 }, C0 + 0.62);
      tl.to("#igBtn .on", { opacity: 1, duration: 0.1 }, C0 + 0.68);
      tl.to("#tap", { x: SX - 6, duration: 0.26, ease: "power2.inOut" }, C0 + 0.9);
      tl.to("#tap", { scale: 0.82, duration: 0.07, yoyo: true, repeat: 1 }, C0 + 1.18);
      tl.to("#igSave", { scale: 0.9, duration: 0.07, yoyo: true, repeat: 1 }, C0 + 1.18);
      tl.to("#bmk", { attr: { fill: "#111" }, duration: 0.1 }, C0 + 1.22);
      tl.set({}, {}, DUR);
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
