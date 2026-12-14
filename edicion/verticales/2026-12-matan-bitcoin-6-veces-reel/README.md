# Reel "A Bitcoin lo han matado 6 veces" (diciembre 2026)

Vertical 1080x1920, 114 s. Bruto Drive `15DhYhzOuqMzkUVlye3cA-UqLxP9BOQO7` (1728x3072, 25 fps, ya grabado como pantalla partida:
cámara arriba en y 267–1413 y TradingView abajo). "Sin mucha parafernalia":
- **Arriba (0–1000):** cámara (`crop=1728:1146:0:267` → 1508x1000) con seguimiento de cara en una ventana de 1080.
- **Abajo (1190–1710):** solo el gráfico de TradingView (`crop=1562:752:90:1770` → 1080x520), sin barra del Mac ni dock, con aire encima.
- Entre 3,27 y 5,07 s el bruto trae un acercamiento a pantalla completa: se pone en la ventana de la cara (`facez.mp4`) y el gráfico se congela.
  `facez.mp4` empieza 2 fotogramas antes (3,2 s, primer fotograma repetido): si no, el primer fotograma del vídeo sale vacío y se veía un negro.
- Subtítulos palabra a palabra centrados en la franja negra entre la cara y el gráfico (1000–1190).
- **v2:** columna de 6 calaveras a la izquierda (siluetas vacías). En cada "muerte" se enciende la suya (v3: 11,1 / 29,8 / 41,3 / 51,6 "COVID" / 69,3 "nueva caída… Luna, FTX" / 87,6 s), con un pop suave
  y cuando Bitcoin se recupera se tacha en diagonal por el centro con una línea verde (13,4 / 33,9 / 48,7 / 61,8 / 80,0 s).
  La 6ª (la caída de ahora) se queda encendida, sin tachar.
- Final: último fotograma congelado 1,4 s y pastilla de Instagram. Sin zooms, sin filtro de color (BT.601), audio −14 LUFS.

Regenerar `index.html`: `python3 gen.py` (lee `words.json`, `face.json` y `plantilla.tpl`).
