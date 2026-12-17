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

## v2 · caras reales en las medallas (pedido de Unai)
Al girar, la medalla muestra la foto del inversor dentro del aro dorado (`assets/foto_XX.png`, 460 px, recortados con BiRefNet sobre fondo
dorado oscuro uniforme; script `fotos/cutone.py`). Capital Economics es una empresa: sigue con sus iniciales "CE".
Origen de cada foto (Wikimedia Commons solo tiene foto libre de Paul Tudor Jones; la API de Commons estaba bloqueada para este servidor):
| Medalla | Foto |
|---|---|
| Stanley Druckenmiller | miniatura de su entrevista en Bloomberg Television (YouTube `9kH01CNISeQ`) |
| Paul Tudor Jones | Wikimedia Commons `File:Paul_Tudor_Jones_2006.jpg` (licencia libre) |
| Michael Burry | miniatura de YouTube `wT-XREXEt-U` (su foto de prensa con gafas) |
| Ray Dalio | miniatura de su entrevista de la Academy of Achievement 2012 (YouTube `ALNpNA93qw8`) |
| Leon Cooperman | miniatura de su entrevista en OneWire (YouTube `bkp9CSuADHw`) |
| Joachim Klement | miniatura del CFA Institute (YouTube `YPl6jqLZptg`) |
Las de YouTube son fotos de prensa/entrevistas (no libres); se usan pequeñas, como retrato de quién dice la cita.

## v3 · sin cortar los nombres (pedido: "no me cortes los nombres, que los lea")
Bruto seguido de principio a fin (41,2 s con 0,9 s congelados al final para la pastilla): se oye a Unai decir cada nombre y la medalla
gira justo cuando empieza a decirlo (4,02 · 10,78 · 16,46 · 24,52 · 28,10 · 32,97 · 36,94 s, medidos). `build.py` con `FULL = True`.
La música va por debajo de la voz todo el rato; los golpes caen en cada nombre.
