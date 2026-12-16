<!doctype html>
<html lang="es" data-resolution="landscape">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="assets/gsap.min.js"></script>
    <style>
      @font-face { font-family: "Inter"; font-weight: 500; src: url(assets/fonts/inter-latin-500-normal.woff2) format("woff2"); }
      @font-face { font-family: "Inter"; font-weight: 800; src: url(assets/fonts/inter-latin-800-normal.woff2) format("woff2"); }
      @font-face { font-family: "InstrumentSerif"; font-style: italic; src: url(assets/fonts/instrument-serif-latin-400-italic.woff2) format("woff2"); }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1920px; height: 1080px; overflow: hidden; background: #000; }
      #root { position: relative; width: 1920px; height: 1080px; overflow: hidden; background: #000; font-family: "Inter", sans-serif; }
      #bg { position: absolute; inset: 0; background: radial-gradient(ellipse 62% 70% at 50% 46%, #262423 0%, #121110 45%, #000 100%); }
      #glow { position: absolute; inset: 0; background: radial-gradient(ellipse 38% 42% at 50% 44%, rgba(255,244,225,0.10), transparent 70%); }
      #grain { position: absolute; inset: -20px; background-image: url(assets/grano.png); background-size: 512px 512px; opacity: 0.07; mix-blend-mode: screen; }
      #vig { position: absolute; inset: 0; background: radial-gradient(ellipse 75% 75% at 50% 50%, transparent 55%, rgba(0,0,0,0.85) 100%); }
      .q { position: absolute; inset: 0; }
      .qs { position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; padding-bottom: 40px; }
      .mark { font-family: "InstrumentSerif"; font-style: italic; font-size: 260px; line-height: 0.5; height: 100px; color: rgba(255,255,255,0.16); margin-bottom: 10px; }
      .qt { max-width: 1520px; text-align: center; font-family: "InstrumentSerif", serif; font-style: italic; font-size: 98px; line-height: 1.14; color: #f6f3ee; }
      .qt.long { font-size: 86px; max-width: 1600px; }
      .w { display: inline-block; white-space: nowrap; margin: 0 0.12em; }
      .w > span { display: inline-block; opacity: 0; }
      .w i { font-style: normal; }
      .who { margin-top: 64px; display: flex; flex-direction: column; align-items: center; }
      .ln { width: 90px; height: 2px; background: rgba(255,255,255,0.75); transform: scaleX(0); margin-bottom: 26px; }
      .nm { font-weight: 800; font-size: 50px; color: #fff; letter-spacing: 0.3em; padding-left: 0.3em; opacity: 0; white-space: nowrap; }
      .rl { margin-top: 16px; font-weight: 500; font-size: 30px; color: #9c9893; letter-spacing: 0.08em; opacity: 0; }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="__DUR__" data-width="1920" data-height="1080">
      <div id="bg" class="clip" data-start="0" data-duration="__DUR__" data-track-index="0"></div>
      <div id="glow" class="clip" data-start="0" data-duration="__DUR__" data-track-index="1"></div>
      <div id="qs" class="clip" data-start="0" data-duration="__DUR__" data-track-index="2" style="position:absolute;inset:0;"></div>
      <div id="vig" class="clip" data-start="0" data-duration="__DUR__" data-track-index="3"></div>
      <div id="grain" class="clip" data-start="0" data-duration="__DUR__" data-track-index="4"></div>
    </div>
    <script>
      const DUR = __DUR__;
      const L = __L__;
      const tl = gsap.timeline({ paused: true });
      // grano de película (salta de posición 12 veces por segundo) y luz que respira
      tl.fromTo("#grain", { backgroundPosition: "0px 0px" }, { backgroundPosition: `${Math.round(DUR * 12) * 173}px ${Math.round(DUR * 12) * 97}px`, duration: DUR, ease: `steps(${Math.round(DUR * 12)})` }, 0);
      tl.fromTo("#glow", { opacity: 0.55 }, { opacity: 1, duration: 3.2, ease: "sine.inOut", yoyo: true, repeat: Math.ceil(DUR / 3.2) }, 0);
      tl.fromTo("#bg", { opacity: 0 }, { opacity: 1, duration: 1.2, ease: "power1.out" }, 0);
      L.forEach((q, i) => {
        const wrap = document.createElement("div"); wrap.className = "q";
        const long = q.words.length > 12;
        wrap.innerHTML = `<div class="qs"><div class="mark">“</div><div class="qt${long ? " long" : ""}"></div>
          <div class="who"><div class="ln"></div><div class="nm">${q.who[0]}</div><div class="rl">${q.who[1]}</div></div></div>`;
        const qt = wrap.querySelector(".qt");
        const spans = [];
        q.words.forEach(([w, t]) => { if (!w) return; const o = document.createElement("span"); o.className = "w"; const s = document.createElement("span"); s.innerHTML = w; o.appendChild(s); qt.appendChild(o); qt.appendChild(document.createTextNode(" ")); spans.push([s, t]); });
        document.getElementById("qs").appendChild(wrap);
        const end = q.out + 0.5;
        tl.fromTo(wrap.querySelector(".mark"), { opacity: 0 }, { opacity: 1, duration: 0.6 }, q.t - 0.25);
        tl.fromTo(wrap.querySelector(".qs"), { scale: 1 }, { scale: 1.045, duration: end - q.t + 0.25, ease: "none" }, q.t - 0.25);
        spans.forEach(([s, t]) => tl.fromTo(s, { opacity: 0, y: 16, filter: "blur(12px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.55, ease: "power2.out" }, t - 0.05));
        tl.fromTo(qt, { opacity: 1 }, { opacity: 0.62, duration: 0.8 }, q.name);
        tl.fromTo(wrap.querySelector(".ln"), { scaleX: 0 }, { scaleX: 1, duration: 0.6, ease: "power3.out" }, q.name);
        tl.fromTo(wrap.querySelector(".nm"), { opacity: 0, scale: 1.18, filter: "blur(8px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: 1.1, ease: "power3.out" }, q.name);
        tl.fromTo(wrap.querySelector(".rl"), { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.6, ease: "power2.out" }, q.name + 0.4);
        tl.fromTo(wrap, { opacity: 1 }, { opacity: 0, duration: i === L.length - 1 ? 1.0 : 0.45, ease: "power1.in" }, q.out);
      });
      tl.set({}, {}, DUR);
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
