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
