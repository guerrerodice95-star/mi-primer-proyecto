      const mk = (html, cls, style, par) => { const d = document.createElement("div"); if (cls) d.className = cls; if (style) d.style.cssText = style; d.innerHTML = html || ""; (par || $("#fx")).appendChild(d); return d; };
      const pop = (e, t, from) => tl.fromTo(e, Object.assign({ opacity: 0, scale: 0.6, y: 24 }, from || {}), { opacity: 1, scale: 1, x: 0, y: 0, duration: 0.4, ease: "back.out(1.9)" }, t);
      const fade = (e, t, d = 0.25) => tl.to(e, { opacity: 0, duration: d }, t);
      // keyword = outer wrapper (fade out) + inner (fade in): one tween per element, so frames render the same in any seek order
      const kw = (html, t0, t1) => { const o = mk("", "", "position:absolute;inset:0;"); const k = mk(html, "kw", "", o);
        tl.fromTo(k, { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.3, ease: "back.out(2)", immediateRender: true }, t0);
        if (t1) tl.fromTo(o, { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, t1); return k; };
      FACE.forEach((f, i) => { const v = Math.max(-50, Math.min(50, (1280 - f.x) * 0.75));
        if (!i) tl.set("#track", { x: v }, 0); else tl.to("#track", { x: v, duration: f.t - FACE[i - 1].t, ease: "none" }, FACE[i - 1].t); });

      // ---------- camera: dry cut / lateral (news) / dry cut / glass (gauge) ----------
      const sideR = (t, s = 1.0) => { tl.to(cam, { x: 470, scale: s, duration: 0.6, ease: "power3.inOut" }, t); tl.to("#fadeL", { opacity: 1, duration: 0.45 }, t + 0.1); };
      const full = (t, s = 1.06) => { tl.to(cam, { x: 0, scale: s, duration: 0.6, ease: "power3.inOut" }, t); tl.to(["#fadeL", "#fadeR"], { opacity: 0, duration: 0.3 }, t + 0.05); };
      tl.set(cam, { x: 0, scale: 1.06 }, 0);
      tl.to(cam, { scale: 1.09, duration: 2.3, ease: "none" }, 0.02);
      tl.set(cam, { scale: 1.17 }, 2.36);                 // dry cut: "con Bitcoin"
      sideR(3.0, 1.0);
      full(8.15, 1.06);
      tl.set(cam, { scale: 1.16 }, 9.55);                 // dry cut: "miedo en el cuerpo"
      tl.set(cam, { scale: 1.06 }, 10.42);
      tl.to(cam, { scale: 1.1, duration: 3.6, ease: "none" }, 10.44);

      // ---------- 0–2.9 ----------
      kw(`<span class="serif">los ordenadores</span><b class="box">CUÁNTICOS ⚛️</b>`, 0.0, 2.3);
      kw(`<span class="serif">van a acabar con</span><b class="box red">BITCOIN</b>`, 2.36, 2.95);

      // ---------- 3.0–8.1: titular tras titular (real headlines, stacked on the left) ----------
      const NEWS = [["n36", 3.7, -2.2, 70, 70, 760], ["n37", 5.1, 1.6, 60, 380, 860], ["n38", 5.62, -1.4, 90, 540, 720], ["n39", 6.34, 2.0, 60, 770, 800]];
      const nEls = NEWS.map(([f, t, r, x, y, w]) => {
        const e = mk(`<img src="assets/news/${f}.png" style="width:100%;display:block">`, "ov", `left:${x}px;top:${y}px;width:${w}px;padding:14px;background:#fff;border-radius:14px;box-shadow:0 24px 60px rgba(0,0,0,.6);`);
        tl.fromTo(e, { opacity: 0, y: 70, rotation: r * 2, scale: 0.92 }, { opacity: 1, y: 0, rotation: r, scale: 1, duration: 0.45, ease: "power3.out" }, t);
        return e; });
      nEls.forEach((e, i) => { if (i < nEls.length - 1) tl.to(e, { filter: "brightness(.85)", duration: 0.3 }, NEWS[i + 1][1]); });
      tl.to(nEls, { opacity: 0, x: -60, duration: 0.3, stagger: 0.04 }, 7.95);

      // ---------- 8.3–10.4: fear ----------
      kw(`<span class="serif">meternos el</span><b class="box red">MIEDO 😨</b>`, 9.55, 10.4);

      // ---------- 10.46–14.08: Fear & Greed at record lows (glass, camera still; real CoinMarketCap data) ----------
      // CoinMarketCap-style card (dark, segmented arc, white dot)
      const SEG = [["#ea3943", 180, 150], ["#ea8c00", 146, 112], ["#f3d42f", 108, 74], ["#93d900", 70, 36], ["#16c784", 32, 0]];
      const P = (a, r) => [280 + r * Math.cos(a * Math.PI / 180), 250 - r * Math.sin(a * Math.PI / 180)];
      const arcs = SEG.map(([c, a0, a1]) => { const [x0, y0] = P(a0, 190), [x1, y1] = P(a1, 190); return `<path d="M${x0.toFixed(1)} ${y0.toFixed(1)} A190 190 0 0 1 ${x1.toFixed(1)} ${y1.toFixed(1)}" fill="none" stroke="${c}" stroke-width="22" stroke-linecap="round"/>`; }).join("");
      const g = mk(`<div style="font-size:34px;font-weight:800;line-height:1.2;color:#fff;padding:0 34px">Índice de Miedo y Codicia<br>de Criptomonedas de CMC</div>
        <svg width="560" height="300" viewBox="0 0 560 300" style="display:block;margin-top:10px">${arcs}
          <circle id="dot" cx="${P(180, 190)[0]}" cy="${P(180, 190)[1]}" r="17" fill="#fff" stroke="#222531" stroke-width="5"/>
          <text id="fgv" x="280" y="225" text-anchor="middle" font-size="120" font-weight="900" fill="#fff" font-family="Inter">50</text>
          <text id="fgl" x="280" y="275" text-anchor="middle" font-size="30" font-weight="600" fill="#a1a7bb" font-family="Inter">Neutral</text></svg>
        <div style="padding:0 34px;font-size:20px;font-weight:600;color:#808a9d">CoinMarketCap · 9 dic 2026</div>`, "ov", "left:1290px;top:130px;width:560px;padding:30px 0 26px;border-radius:26px;background:#222531;box-shadow:0 24px 60px rgba(0,0,0,.55);");
      pop(g, 10.5, { x: 40 });
      const fv = { v: 50 };
      const upd = () => { const v = fv.v, ang = 180 - (v / 100) * 180, [x, y] = P(ang, 190);
        $("#dot").setAttribute("cx", x); $("#dot").setAttribute("cy", y); $("#fgv").textContent = Math.round(v);
        $("#fgl").textContent = v < 25 ? "Miedo extremo" : v < 45 ? "Miedo" : v < 55 ? "Neutral" : "Codicia"; };
      tl.to(fv, { v: 4, duration: 1.3, ease: "power2.inOut", onUpdate: upd }, 10.7);
      const rec = mk(`<span style="font-size:62px">📉</span><div><b style="display:block;font-size:46px;font-weight:900">MÍNIMO HISTÓRICO</b><span style="font-size:26px;font-weight:700;opacity:.9">2 de 100 · 5 dic 2026 · nunca había estado tan bajo</span></div>`, "glass chip ov", "left:110px;top:640px;");
      pop(rec, 13.06, { x: -40 });
      tl.to(g, { x: -8, duration: 0.05, yoyo: true, repeat: 5, ease: "none" }, 13.1);
