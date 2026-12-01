      const mk = (html, cls, style, par) => { const d = document.createElement("div"); if (cls) d.className = cls; if (style) d.style.cssText = style; d.innerHTML = html || ""; (par || $("#fx")).appendChild(d); return d; };
      const pop = (e, t, from) => tl.fromTo(e, Object.assign({ opacity: 0, scale: 0.6, y: 24 }, from || {}), { opacity: 1, scale: 1, x: 0, y: 0, duration: 0.4, ease: "back.out(1.9)" }, t);
      const fade = (e, t, d = 0.25) => tl.to(e, { opacity: 0, duration: d }, t);
      const kw = (html, t0, t1, top) => { const k = mk(html, "kw", top ? `top:${top}px` : ""); tl.fromTo(k, { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.3, ease: "back.out(2)" }, t0); if (t1) fade(k, t1, 0.2); return k; };
      FACE.forEach((f, i) => {
        const v = Math.max(-50, Math.min(50, (1280 - f.x) * 0.75));
        if (!i) tl.set("#track", { x: v }, 0); else tl.to("#track", { x: v, duration: f.t - FACE[i - 1].t, ease: "none" }, FACE[i - 1].t);
      });
      // ---------- camera ----------
      const sideL = (t, s = 1.0) => { tl.to(cam, { x: -470, scale: s, duration: 0.6, ease: "power3.inOut" }, t); tl.to("#fadeR", { opacity: 1, duration: 0.45 }, t + 0.1); };
      const full = (t, s = 1.06) => { tl.to(cam, { x: 0, scale: s, duration: 0.6, ease: "power3.inOut" }, t); tl.to(["#fadeL", "#fadeR"], { opacity: 0, duration: 0.3 }, t + 0.05); };
      tl.set(cam, { x: 470, scale: 1.0 }, 0); tl.set("#fadeL", { opacity: 1 }, 0);
      full(2.3, 1.06);
      tl.to(cam, { scale: 1.09, duration: 2.3, ease: "none" }, 2.9);
      tl.set(cam, { scale: 1.17 }, 5.24);            // dry cut: "quédate hasta el final"
      tl.to(cam, { scale: 1.2, duration: 3.4, ease: "none" }, 5.26);
      sideL(8.75, 1.0);

      // ---------- A 0–2.3: previous cycles (real BTC drawdowns, card left) ----------
      const cA = mk(`<div style="position:absolute;left:56px;top:56px;font-size:28px;font-weight:800;letter-spacing:.16em;color:#c9a54c">ANTERIORES CICLOS</div>
          <div style="position:absolute;left:56px;top:100px;font-size:50px;font-weight:900">Bitcoin <span style="color:#ff7a7e">desde máximos</span></div>
          <div style="position:absolute;left:56px;right:56px;top:220px;height:4px;background:rgba(255,255,255,.35)"></div>
          <div id="bars" style="position:absolute;left:56px;right:56px;top:224px;height:540px;display:flex;justify-content:space-around"></div>
          <div style="position:absolute;left:56px;bottom:22px;font-size:20px;font-weight:700;color:#6b7280">Datos reales: Yahoo Finance (cierres diarios) · 1 dic 2026</div>`, "card", "left:80px;opacity:1;");
      const B = [["2018", "dic 17 → dic 18", 83.4, 0.0], ["2022", "nov 21 → nov 22", 76.6, 0.5], ["HOY", "oct 25 → hoy", 50.9, 1.38]];
      const bars = B.map(([y, sub, v, t], i) => {
        const hoy = y === "HOY";
        const c = mk(`<div class="bf" style="width:150px;height:${v / 83.4 * 400}px;border-radius:0 0 16px 16px;background:${hoy ? "linear-gradient(180deg,#ff8a8e,#e5484d)" : "linear-gradient(180deg,rgba(229,72,77,.55),rgba(229,72,77,.25))"};transform-origin:50% 0;${hoy ? "box-shadow:0 0 40px rgba(229,72,77,.6)" : ""}"></div>
            <div style="margin-top:12px;font-size:52px;font-weight:900;color:${hoy ? "#ff7a7e" : "#e8e8e8"}">−${String(Math.round(v))} %</div>
            <div style="font-size:34px;font-weight:900;${hoy ? "color:#f0d488" : ""}">${y}</div><div style="font-size:20px;font-weight:700;color:#8b93a1">${sub}</div>`, "", "display:flex;flex-direction:column;align-items:center;opacity:0;", $("#bars"));
        if (t === 0) { tl.set(c, { opacity: 1 }, 0); return c; }
        tl.fromTo(c, { opacity: 0 }, { opacity: 1, duration: 0.2 }, t);
        tl.fromTo(c.querySelector(".bf"), { scaleY: 0 }, { scaleY: 1, duration: 0.6, ease: "power3.out" }, t);
        return c;
      });
      tl.to(cA, { opacity: 0, x: -50, duration: 0.25, ease: "power2.in" }, 2.25);

      // ---------- B 2.4–5.1: extreme panic (real Fear & Greed, glass in front, camera still) ----------
      const g = mk(`<svg width="560" height="330" viewBox="0 0 560 330">
          <defs><linearGradient id="fg" x1="0" x2="1"><stop offset="0" stop-color="#e5484d"/><stop offset=".45" stop-color="#f0a33a"/><stop offset=".7" stop-color="#f0d488"/><stop offset="1" stop-color="#16c784"/></linearGradient></defs>
          <path d="M60 290 A220 220 0 0 1 500 290" fill="none" stroke="rgba(255,255,255,.12)" stroke-width="40" stroke-linecap="round"/>
          <path d="M60 290 A220 220 0 0 1 500 290" fill="none" stroke="url(#fg)" stroke-width="40" stroke-linecap="round" opacity=".95"/>
          <g id="needle"><line x1="280" y1="290" x2="280" y2="110" stroke="#fff" stroke-width="10" stroke-linecap="round"/><circle cx="280" cy="290" r="20" fill="#fff"/></g>
        </svg>
        <div id="fgv" style="text-align:center;margin-top:-70px;font-size:120px;font-weight:900;color:#ff7a7e;font-variant-numeric:tabular-nums">50</div>
        <div style="text-align:center;font-size:42px;font-weight:900;letter-spacing:.06em">MIEDO EXTREMO</div>
        <div style="text-align:center;margin-top:6px;font-size:22px;font-weight:700;opacity:.7">Fear &amp; Greed · CoinMarketCap · 1 dic 2026</div>`, "glass ov", "left:1290px;top:150px;width:560px;padding:34px 0 30px;");
      gsap.set("#needle", { rotation: 0, svgOrigin: "280 290" });
      pop(g, 2.4, { x: 40 });
      const fv = { v: 50 };
      tl.to(fv, { v: 12, duration: 1.2, ease: "power2.inOut", onUpdate: () => { $("#fgv").textContent = Math.round(fv.v); } }, 2.55);
      tl.to("#needle", { rotation: -90 + (12 / 100) * 180, svgOrigin: "280 290", duration: 1.2, ease: "power2.inOut" }, 2.55);
      const pan = mk(`<span style="font-size:70px">😱</span><div><b style="display:block;font-size:54px;font-weight:900">PÁNICO EXTREMO</b><span style="font-size:28px;font-weight:700;opacity:.85">se apodera del mercado</span></div>`, "glass chip ov", "left:110px;top:620px;");
      pop(pan, 3.42);
      tl.to(g, { x: -8, duration: 0.05, yoyo: true, repeat: 5, ease: "none" }, 3.75);
      tl.to([g, pan], { opacity: 0, duration: 0.25 }, 5.05);

      // ---------- C 5.24–8.75: stay until the end ----------
      kw(`<b class="box">QUÉDATE HASTA EL FINAL</b>`, 5.24, 7.25);
      const pb = mk(`<div id="pbf" style="height:100%;width:100%;border-radius:8px;background:linear-gradient(90deg,#c9a54c,#f0d488);transform-origin:0 50%"></div>`, "ov", "left:560px;right:560px;top:990px;height:14px;border-radius:8px;background:rgba(255,255,255,.15);");
      tl.to(pb, { opacity: 1, duration: 0.3 }, 5.35);
      tl.fromTo("#pbf", { scaleX: 0 }, { scaleX: 1, duration: 1.8, ease: "power1.inOut" }, 5.4);
      fade(pb, 7.25, 0.2);
      kw(`<span class="serif">qué estoy</span><b class="box">COMPRANDO 🛒</b>`, 7.92, 8.75);

      // ---------- D 8.75–14.12: buying / sold (lateral, card right, locked until the end) ----------
      const cD = mk(`<div style="position:absolute;left:52px;top:48px;font-size:28px;font-weight:800;letter-spacing:.16em;color:#c9a54c">MI CARTERA</div>
          <div id="buy" style="position:absolute;left:44px;right:44px;top:100px"></div>
          <div id="sold" style="position:absolute;left:44px;right:44px;top:520px"></div>`, "card", "left:1040px;");
      const head = (txt, col, par) => mk(`<span style="width:22px;height:22px;border-radius:50%;background:${col};box-shadow:0 0 14px ${col}"></span><b style="font-size:40px;font-weight:900">${txt}</b>`, "", "display:flex;align-items:center;gap:16px;height:70px;opacity:0;", par);
      const lock = (par) => mk(`<span style="font-size:40px">🔒</span><span style="flex:1;height:30px;border-radius:10px;background:linear-gradient(90deg,rgba(255,255,255,.22),rgba(255,255,255,.08));filter:blur(1px)"></span><span style="font-size:22px;font-weight:800;color:#8b93a1">AL FINAL</span>`, "", "display:flex;align-items:center;gap:18px;height:84px;margin-top:12px;padding:0 22px;border-radius:20px;background:rgba(255,255,255,.05);border:1.5px solid rgba(255,255,255,.08);opacity:0;", par);
      tl.fromTo(cD, { opacity: 0, x: 60, scale: 0.95 }, { opacity: 1, x: 0, scale: 1, duration: 0.5, ease: "expo.out" }, 8.85);
      const hb = head("Lo que estoy comprando", "#16c784", $("#buy"));
      tl.to(hb, { opacity: 1, duration: 0.25 }, 9.0);
      const tagP = mk(`📍 en estos puntos`, "", "display:inline-block;margin-top:6px;padding:6px 16px;border-radius:12px;background:rgba(22,199,132,.15);color:#6fe0a6;font-size:26px;font-weight:800;opacity:0;", $("#buy"));
      tl.to(tagP, { opacity: 1, duration: 0.25 }, 9.28);
      [9.45, 9.6, 9.75].forEach((t) => { const l = lock($("#buy")); tl.fromTo(l, { opacity: 0, x: 30 }, { opacity: 1, x: 0, duration: 0.3, ease: "power2.out" }, t); });
      const hs = head("Lo que he vendido", "#e5484d", $("#sold"));
      tl.to(hs, { opacity: 1, duration: 0.25 }, 10.62);
      const ls = lock($("#sold"));
      tl.fromTo(ls, { opacity: 0, x: 30 }, { opacity: 1, x: 0, duration: 0.3, ease: "power2.out" }, 10.8);
      const dead = mk(`⚰️ YA HA MUERTO`, "", "position:absolute;left:150px;top:640px;padding:10px 26px;border-radius:16px;border:5px solid #e5484d;color:#ff7a7e;background:rgba(20,10,10,.92);font-size:44px;font-weight:900;transform:rotate(-6deg);opacity:0;", cD);
      tl.fromTo(dead, { opacity: 0, scale: 2 }, { opacity: 1, scale: 1, duration: 0.25, ease: "power4.in" }, 13.6);
      tl.to(cD, { x: -8, duration: 0.05, yoyo: true, repeat: 3, ease: "none" }, 13.86);
