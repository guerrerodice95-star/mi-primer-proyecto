# Intro YouTube "2027" · citas de grandes inversores (diciembre 2026)

1920x1080, 44,7 s. Bruto Drive `101nVxzU0QCLZ3FTQFPlmpOFGnF717rOb` (3840x2160, solo se usa el audio). **Sin cara** (pedido de Unai):
fondo negro con degradado desde el centro, grano de película y viñeta; cada frase en blanco (Instrument Serif cursiva) aparece palabra a palabra
mientras la dice, y después la firma en silencio (nombre en mayúsculas espaciadas + por qué es conocido) con un golpe musical suave.

**Su voz al decir cada nombre se corta** (lo pronunciaba mal). Tramos que se quedan (s del bruto, comprobados con Whisper trozo a trozo):
0,00–4,06 · 6,33–10,88 · 12,68–16,64 · 18,96–24,42 · 26,10–28,29 · 29,58–33,15 · 34,50–37,25.
**v2:** antes se cortaba el "-te" final de "veintisiete" (y de "importante"): la "t" lleva un silencio justo antes y se cortaba ahí.
Ahora el corte va después de la última vocal, medido con energía/espectro (cierre + explosión de la "t" y luego la "e").

| Frase | Firma en pantalla |
|---|---|
| No recuerdo un momento de mayor incertidumbre en toda mi carrera. | STANLEY DRUCKENMILLER · Inversor legendario · Duquesne Family Office |
| 2027 será muy complicado. Estaré en corto todo el año. | PAUL TUDOR JONES · Fundador de Tudor Investment |
| Los mercados están entre 0 y 9 meses de un techo importante. | MICHAEL BURRY · El inversor de «La gran apuesta» (él decía "Barrie") |
| De las midterm a las presidenciales del 2028 se abre un periodo particularmente arriesgado. | RAY DALIO · Fundador de Bridgewater Associates |
| Veo recesión en el 2027. | LEON COOPERMAN · Fundador de Omega Advisors (decía "Leo Kuperman") |
| El S&P 500 caerá un 30 % en 2027. | JOACHIM KLEMENT · Estratega de inversiones (decía "Joaquín Clement") |
| La burbuja reventará en 2027. | CAPITAL ECONOMICS · Consultora de análisis macroeconómico |

**Música original, sin copyright:** la compone `build.py` (Re menor: cuerdas sintetizadas con la progresión i–VI–III–VII, dron grave que crece,
latido suave durante las frases y golpe grave suave + brillo en cada nombre; reverb propia). Se baja sola debajo de la voz.
Regenerar: `python3 build.py voz48.wav` (audio del bruto a 48 kHz) → `python3 mezclar.py` → `ffmpeg … loudnorm=I=-14` → render y unir audio.
