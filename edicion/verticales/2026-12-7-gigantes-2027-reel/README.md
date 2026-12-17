# Reel "7 gigantes avisan sobre 2027" (diciembre 2026)

Vertical 1080x1920, 38,3 s. Bruto Drive `160DEeTCGmtrpT0MCqrzmlcXokkAJWjr2` (1728x3072; cámara en `crop=1728:1664:0:704`).
Mismas 7 citas que la intro `../../horizontales/2026-12-intro-2027-citas/` + "¿Y tú qué opinas? Te leo en comentarios".
Unai lo dejó a mi elección ("te dejo a ti a ver qué haces"). Idea: **"¿quién lo dijo?"**.

- **Arriba (0–880)**: fondo épico oscuro con grano; rótulo fijo "⚠️ 7 GIGANTES AVISAN SOBRE 2027" + contador 1/7…7/7 (para retener).
  Medalla dorada 3D con "?" mientras dice la frase (palabra a palabra, Instrument Serif cursiva); al acabar, la medalla **gira**
  y revela las iniciales + nombre (Anton) + oficio con icono (🏦 📉 🎬 🌍 🏛️ 📊 🏢), con golpe musical.
- **Abajo (880–1920)**: Unai hablando (cámara completa, sin zoom, sin filtro; BT.601, render en png). Color comprobado ±2.
- **Su voz al decir cada nombre se corta** (los pronuncia mal) y la imagen se queda quieta 1,35 s mientras sale el nombre.
  Tramos que se quedan (s del bruto, comprobados con Whisper): 0–3,84 · 6,06–10,63 · 12,49–16,45 · 18,78–24,18 · 25,93–28,09 ·
  29,41–32,96 · 34,33–36,76 · 38,24–40,32. (En "veintisiete"/"importante" se corta después de la "-te".)
- Final: "¿Y TÚ QUÉ OPINAS?" + "💬 Te leo en comentarios" + pastilla de seguir. Primer fotograma ya completo (sirve de portada).
- **Música original** sintetizada en `build.py` (mismo motor que la intro, sin copyright), por debajo de la voz; −14 LUFS.
- **Sin fotos reales de los inversores**: Wikimedia Commons bloqueó las descargas desde el servidor (429). Si Unai pasa fotos,
  se pueden meter dentro de las medallas.

Regenerar: `python3 build.py bruto voz48.wav` → `python3 mezclar.py` → loudnorm −14 → `hyperframes render --video-frame-format png` → unir audio.
