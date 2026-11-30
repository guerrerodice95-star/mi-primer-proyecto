# Trial A del reel IBEX por presidentes (noviembre 2026)

Para Trial Reels de Instagram (que no lo detecte como el mismo):
- **Sin Unai**: solo el gráfico, **centrado** en la pantalla (1080x1320 en y=300–1620) sobre gris oscuro #262628.
- **Fondo del gráfico invertido** de blanco a gris oscuro con `invert.py`: los píxeles neutros (fondo, textos, rejilla) se invierten
  (blanco → gris oscuro, negro → claro); los de color (líneas y cifras) se mantienen y los oscuros se aclaran un poco para que se lean;
  las fotos y la bandera de la cabecera (y < 285) se protegen con una máscara sacada de un fotograma y no se tocan.
  `python3 invert.py x.mp4 chart_dark.mp4 ref_hdr.png` (ref_hdr = fotograma del segundo 1 del vídeo original).
- **Feijóo arriba** (foto que mandó Unai, recortada sin fondo con BiRefNet), 250x250 como los demás, con un **"?"** dorado al lado.
- **Pastilla de Instagram** igual que en la original, ahora debajo del gráfico (`top: 1660px`), sin taparlo.
- Audio: el del vídeo del gráfico, normalizado.
