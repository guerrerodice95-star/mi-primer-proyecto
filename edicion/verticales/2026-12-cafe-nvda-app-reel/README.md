# Reel café + gráfica de NVIDIA estilo app (diciembre 2026)

Vertical 1080x1920, 40,04 s. Mismo montaje que `../2026-12-cafe-btc-app-reel/`, pero la gráfica de abajo es una **réplica**
de la grabación de pantalla de la app (https://x.com/aura_xt/status/2129085981982937299), con NVDA/USD en lugar de BTC/USD.

- **Arriba (0–600):** Unai con el café (bruto Drive `1MHeyMtb5FSqnujWRUc3380nlhV7Qu3pY`, desde 6,7 s, `crop=2880:1600:378:0`).
  Este bruto viene etiquetado bt709: se pasa a BT.601 por RGB (ver "No cambiar el color de la persona" en `COMO-EDITAR.md`).
- **Abajo (600–1920):** `grafica/` genera `chart.mp4` (misma pantalla blanca, cabecera, precio, 24h, pestañas, velas, ejes,
  máximo/mínimo anotados, caja del precio actual, volumen). Recorte `1768:2640:0:280`, escalado a 1250 de alto y 70 px de aire arriba.
- **Marca de agua** "@TheCryptons_" al 5 %; la de la app original no se copia. Pastilla de Instagram al final.
- **Audio:** la música del vídeo original de la app, normalizada.

## Ruta de precios (paradas de ~0,73 s, como en la grabación original)
Histórico real de Yahoo hasta 09-12-2026 (132,82) → 150 → 119 (marca B) → lateral → 120 → lateral → 180 → 133 → 220 → 190 → 242
→ 200 → lateral → 280 → 240 → 260 → 200 → 260 → lateral → 300 → 280 → 320 → lateral → 360 (marzo 2028) → se aleja la gráfica entera.

## Rehacerlo con otro activo
1. Descargar el histórico: `curl -A "Mozilla/5.0" "https://query1.finance.yahoo.com/v8/finance/chart/TICKER?range=1y&interval=1d" > grafica/historico-nvda.json`
2. Cambiar en `grafica/generar_datos.py` la lista `L` (objetivo, días, tipo) y en `grafica/app.html` el nombre/logo/colores.
3. `python3 grafica/generar_datos.py grafica && node grafica/grabar.js $PWD/grafica all` → `grafica/chart.mp4` (copiar a `assets/`).
   `node grafica/grabar.js $PWD/grafica test 0 500 1200` saca fotogramas sueltos para revisar.
