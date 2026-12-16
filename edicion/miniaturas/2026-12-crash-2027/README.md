# Miniatura intro 2027 · "¿CRASH EN 2027?" / "AVISAN 2027" (diciembre 2026)

1280x720, dos versiones para A/B: `miniatura_2027_A.png` ("¿CRASH" blanco + "EN 2027?" rojo) y `miniatura_2027_B.png` ("AVISAN" + "2027" gigante).
- **Unai a la izquierda**: fotograma 10,0 s del bruto de la intro (Drive `101nVxzU0QCLZ3FTQFPlmpOFGnF717rOb`), cejas arriba y boca de "uff".
  Recortado con BiRefNet (`rembg`, modelo `birefnet-portrait`; procesar una imagen cada vez y a ~1300 px, si no se queda sin memoria).
  Color casi natural: un poco de moreno (tonos medios −7 % luz, verde −3,5 %, azul −8 %) y contraste ×1,05 (`person_tan.png`).
  Resplandor rojo suave (55 %) y filo de luz (35 %), como en `../2026-12-mismo-miedo/` v4.
- **Gráfico real**: S&P 500 semanal de los últimos 3 años (Yahoo `^GSPC`, `spx_w.json`, último 6.900) y flecha roja discontinua
  hasta −30 % (la previsión de Joachim Klement que sale en la intro), con etiqueta "−30 %".
- Fondo rojo oscuro con humo y viñeta, título en Anton con contorno negro.
Regenerar: `node shot.js` en esta carpeta.

## v2 · con la foto de "MISMO MIEDO" (la que pidió Unai)
Misma composición de fondo (rojo con humo, S&P 500 real y −30 %), pero con su foto de `../2026-12-mismo-miedo/` (`person_tan.png`, cara seria
y dedo señalando; copiada como `miedo_person.png` con su resplandor y filo).
- `miniatura_2027_miedo_A.png`: Unai **a la derecha**, señalando la caída del gráfico; "¿CRASH EN 2027?" a la izquierda.
  (Excepción a "cara a la izquierda": en esa foto señala hacia su derecha.)
- `miniatura_2027_miedo_B.png`: Unai a la izquierda **en espejo** (para que señale al gráfico) y "AVISAN 2027" a la derecha.
Regenerar: `node shot2.js` (usa `thumb2.html`).

## v3 · "¿CRASH EN 2027?" con cara de miedo (la elegida)
Unai prefiere el texto "¿CRASH EN 2027?" y pidió **cara de miedo**. No hay una foto así guardada; se ha sacado del bruto del reel de las 6 muertes
(Drive `15DhYhzOuqMzkUVlye3cA-UqLxP9BOQO7`, segundo 32,2, zona de cámara `crop=1728:1146:0:267`): cejas arriba, ojos abiertos y boca de susto.
Recorte BiRefNet, mismo toque de moreno + contraste ×1,05, resplandor rojo y filo. Unai a la derecha, título a la izquierda,
S&P 500 real con flecha a −30 %. `miniatura_2027_susto_A.png`. Regenerar: `node shot3.js` (usa `thumb3.html`).

## v4 · "¿CRASH EN 2027?" con su cara de susto (manos en la cara) — la buena
Unai mandó su miniatura "BITCOIN HA HECHO SUELO" y pidió **esa cara** (ojos muy abiertos, boca abierta, manos en las mejillas).
Solo había una captura pequeña (≈220x230 px de la cara, `scared_src.png`):
1. **Superresolución x4** con Swin2SR "real-world" en ONNX (Hugging Face `Xenova/swin2SR-realworld-sr-x4-64-bsrgan-psnr`, onnxruntime) → `scared_x4.png`.
2. Recorte BiRefNet; se quita el verde del fondo original (despill y píxeles verdosos **solo en el borde**: si se hace en toda la imagen agujerea los ojos).
3. Cara a la izquierda (pegada al borde, como en su foto), título a la derecha, S&P 500 real con −30 %. Abajo la silueta se funde (hombros cortados en la captura).
`miniatura_2027_crash_susto_A.png`. Regenerar: `node shot4.js` (usa `thumb4.html`). Con la foto original en grande quedaría más nítida.

## v5 · cara de susto integrada (pedido: "intégrala bien, la has ladeado mucho")
- Unai **más hacia dentro** (a 110 px del borde, cabeza entera con aire arriba) y un poco más pequeño; título a 128 px para que no choque.
- **Integración de color**: la captura venía muy naranja y brillante → saturación ×0,88 y brillo ×0,93, y luz roja del fondo
  entrando por los bordes de la silueta (35 %). Resplandor 50 % y filo 30 %.
- Brazo cortado de abajo a la izquierda y hombros: se funden con el fondo (sin cortes rectos).
`miniatura_2027_crash_susto_v2_A.png` (`scared_person_int.png`). Regenerar: `node shot5.js` (usa `thumb5.html`).

## v6 · foto más grande (`miniatura_2027_crash_susto_v3_A.png`, `thumb6.html`)

## v7 · versión pulida (`miniatura_2027_crash_pro_A.png`, `thumb7.html`) — la última
Pedido: "sé que lo puedes hacer mejor". Más en la línea de su miniatura "BITCOIN HA HECHO SUELO":
- **Velas reales del S&P 500** (semanales, abril 2025 → diciembre 2026, Yahoo `^GSPC`, `spx_ohlc.json`) con brillo neón verde/rojo:
  se ve la subida hasta el máximo de octubre y la caída actual; después, **velas huecas discontinuas** (proyección, no datos) hasta −30 %.
- **Flecha amarilla gruesa** con contorno negro bajando junto a la caída hasta la etiqueta "−30 %" (roja, con brillo, girada).
- Título más grande (168 px): "¿CRASH" blanco y "EN 2027?" con degradado rojo, contorno negro grueso, sombra dura y brillo.
- Cara de susto grande (790 px de ancho), un poco más nítida (máscara de enfoque) y con grano fino para que no parezca de plástico.
- Fondo rojo con humo, cuadrícula tenue de gráfico en la zona del gráfico, viñeta y grano general.
Regenerar: `node shot7.js`.
