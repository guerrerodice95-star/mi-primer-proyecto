      const mk = (html, cls, style, par) => { const d = document.createElement("div"); if (cls) d.className = cls; if (style) d.style.cssText = style; d.innerHTML = html || ""; (par || $("#fx")).appendChild(d); return d; };
      const pop = (e, t, from) => tl.fromTo(e, Object.assign({ opacity: 0, scale: 0.6, y: 24 }, from || {}), { opacity: 1, scale: 1, x: 0, y: 0, duration: 0.4, ease: "back.out(1.9)" }, t);
      const fade = (e, t, d = 0.25) => tl.to(e, { opacity: 0, duration: d }, t);
      const kw = (html, t0, t1, top) => { const k = mk(html, "kw", top ? `top:${top}px` : ""); tl.fromTo(k, { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.3, ease: "back.out(2)" }, t0); if (t1) fade(k, t1, 0.2); return k; };

      // keep the head centred
      FACE.forEach((f, i) => {
        const v = Math.max(-50, Math.min(50, (1280 - f.x) * 0.75));
        if (!i) tl.set("#track", { x: v }, 0); else tl.to("#track", { x: v, duration: f.t - FACE[i - 1].t, ease: "none" }, FACE[i - 1].t);
      });

      // ---------- camera ----------
      const sideR = (t, s = 1.0) => { tl.to(cam, { x: 470, scale: s, duration: 0.6, ease: "power3.inOut" }, t); tl.to("#fadeL", { opacity: 1, duration: 0.45 }, t + 0.1); };
      const full = (t, s = 1.06) => { tl.to(cam, { x: 0, scale: s, duration: 0.6, ease: "power3.inOut" }, t); tl.to(["#fadeL", "#fadeR"], { opacity: 0, duration: 0.3 }, t + 0.05); };
      tl.set(cam, { x: 0, scale: 1.06 }, 0);
      tl.to(cam, { scale: 1.09, duration: 3.3, ease: "none" }, 0.05);
      tl.set(cam, { scale: 1.18 }, 3.46);              // dry cut: "inteligencia artificial"
      tl.to(cam, { scale: 1.21, duration: 2.9, ease: "none" }, 3.48);
      sideR(6.45, 1.0);
      full(9.35, 1.06);
      tl.to(cam, { scale: 1.09, duration: 2.9, ease: "none" }, 9.5);
      tl.set(cam, { scale: 1.17 }, 12.42);             // dry cut: "incertidumbre"
      tl.to(cam, { scale: 1.2, duration: 2.4, ease: "none" }, 12.44);

      // ---------- A 0–3.3: negative news every time you open your phone (glass, camera still) ----------
      const N = [
        [0.0, "left:90px;top:110px", "#f7931a", "📉", "MERCADOS", "Bitcoin −22 % en un mes", "Ya está un 51 % por debajo de su máximo"],
        [1.06, "left:1230px;top:150px", "#e5484d", "😱", "MIEDO Y CODICIA", "Miedo extremo: 12 de 100", "El sentimiento del mercado, en mínimos"],
        [1.88, "left:90px;top:330px", "#3861fb", "🔻", "BOLSA", "Nasdaq −11 % desde máximos", "Las tecnológicas, en rojo"],
        [2.54, "left:1230px;top:370px", "#627eea", "⚠️", "MERCADOS", "Ethereum −25 % en 30 días", "Las altcoins siguen cayendo"],
      ];
      const nEls = N.map(([t, pos, c, ic, ap, ti, bd]) => {
        const e = mk(`<div class="ic" style="background:${c}">${ic}</div><div class="tx"><div class="ap"><span>${ap}</span><span>ahora</span></div><b>${ti}</b><span class="bd">${bd}</span></div>`, "noti", pos);
        if (t === 0) tl.set(e, { opacity: 1 }, 0);
        else tl.fromTo(e, { opacity: 0, y: -60, scale: 0.92 }, { opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "back.out(1.6)" }, t);
        return e;
      });
      const src = mk(`Datos reales: CoinGecko, CoinMarketCap y Yahoo Finance · 1 dic 2026`, "ov", "left:60px;bottom:34px;font-size:20px;font-weight:700;color:rgba(255,255,255,.75);text-shadow:0 2px 8px rgba(0,0,0,.8)");
      tl.set(src, { opacity: 1 }, 0); fade(src, 3.2, 0.2);
      tl.to(nEls, { opacity: 0, y: -40, duration: 0.3, stagger: 0.04 }, 3.15);

      // ---------- B 3.4–6.4: AI could ruin everything (dry cut + keywords) ----------
      kw(`<span class="serif">la</span><b class="box">INTELIGENCIA ARTIFICIAL 🤖</b>`, 3.46, 5.05);
      const ar = kw(`<span class="serif">puede</span><b class="box red">ARRUINARLO TODO</b>`, 5.16, 6.35);
      tl.to(ar, { x: -10, duration: 0.05, yoyo: true, repeat: 7, ease: "none" }, 5.84);

      // ---------- C 6.45–9.3: what worries (lateral, card on the left) ----------
      const card = mk(`<div style="position:absolute;left:56px;top:56px;font-size:28px;font-weight:800;letter-spacing:.16em;color:#c9a54c">LO QUE PREOCUPA</div>
          <div id="rks" style="position:absolute;left:44px;right:44px;top:110px"></div>`, "card", "left:80px;");
      const RK = [["🤖", "La IA", 6.6], ["🏛️", "Cambios de gobierno", 6.7], ["🔥", "Revoluciones<br>en países", 7.68], ["📊", "Y un dato…", 9.0]];
      const rks = RK.map(([ic, tx, t]) => { const r = mk(`<i>${ic}</i><b>${tx}</b>`, "rk", "", $("#rks")); tl.fromTo(r, { opacity: 0, x: -30 }, { opacity: 1, x: 0, duration: 0.3, ease: "power2.out" }, t); return r; });
      tl.fromTo(card, { opacity: 0, x: -60, scale: 0.95 }, { opacity: 1, x: 0, scale: 1, duration: 0.5, ease: "expo.out" }, 6.5);
      tl.to(rks[3], { backgroundColor: "rgba(240,212,136,.14)", borderColor: "#c9a54c", duration: 0.25 }, 9.0);
      tl.to(card, { opacity: 0, x: -50, duration: 0.25, ease: "power2.in" }, 9.3);

      // ---------- D 9.4–13.1: a figure that grows the uncertainty ----------
      kw(`<span class="serif">un dato que hace crecer</span><b class="box">MÁS</b>`, 10.06, 12.3);
      const inc = kw(`<span class="serif">la</span><b class="box red">INCERTIDUMBRE</b>`, 12.42, 13.1);

      // ---------- E 13.15–14.88: "J.P. Morgan estima…" (glass, teaser) ----------
      const jp = mk(`<div style="font-size:24px;font-weight:800;letter-spacing:.16em;color:#c9a54c">EL DATO</div>
          <div style="margin-top:8px;font-size:62px;font-weight:900;letter-spacing:-.01em">J.P. Morgan</div>
          <div style="font-size:44px;font-weight:700;color:#f3e3b5">estima<span id="dots"></span></div>`, "glass ov", "left:110px;top:300px;padding:30px 40px;");
      pop(jp, 13.25, { x: -40 });
      ["", ".", "..", "..."].forEach((d, i) => tl.call(() => { $("#dots").textContent = d; }, null, 13.85 + i * 0.25));
      tl.call(() => { $("#dots").textContent = ""; }, null, 13.84);
