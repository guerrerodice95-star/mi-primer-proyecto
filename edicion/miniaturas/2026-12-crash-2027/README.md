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
