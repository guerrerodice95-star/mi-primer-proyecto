      // natural video: no camera motion, original colour; only news screenshots + two glass chips
      const mk = (html, cls, style) => { const d = document.createElement("div"); if (cls) d.className = cls; if (style) d.style.cssText = style; d.innerHTML = html || ""; $("#fx").appendChild(d); return d; };
      tl.set("#fw", { scale: 1, x: 0, y: 0 }, 0);
      const shot = (src, t0, t1, st) => { const e = mk(`<img src="assets/${src}" style="width:100%;display:block;border-radius:22px">`, "ov", st + "border-radius:24px;box-shadow:0 24px 60px rgba(0,0,0,.6);border:2px solid rgba(255,255,255,.18);overflow:hidden;");
        tl.fromTo(e, { opacity: 0, y: 30, scale: 0.94 }, { opacity: 1, y: 0, scale: 1, duration: 0.35, ease: "power3.out" }, t0); tl.to(e, { opacity: 0, duration: 0.25 }, t1); return e; };
      shot("elon.png", 3.1, 9.85, "left:150px;right:150px;top:990px;");
      shot("ct.png", 31.25, 35.4, "left:150px;right:150px;top:120px;");
      const chip = (html, t0, t1, st) => { const e = mk(html, "coin", st);
        tl.fromTo(e, { opacity: 0, scale: 0.7, y: 20 }, { opacity: 1, scale: 1, y: 0, duration: 0.35, ease: "back.out(2)" }, t0); tl.to(e, { opacity: 0, duration: 0.25 }, t1); return e; };
      chip(`<span style="font-size:64px">🏦</span><div><b>TU DINERO</b><small>en el banco, en peligro</small></div>`, 18.1, 23.2, "left:60px;top:200px;");
      chip(`<span style="font-size:64px">🏥</span><div><b>HISTORIALES MÉDICOS</b><small>tus datos de salud</small></div>`, 24.8, 30.7, "right:60px;top:200px;");
