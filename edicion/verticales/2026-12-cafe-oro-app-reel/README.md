# Reel café + gráfica del oro estilo app (diciembre 2026)

Igual que `../2026-12-cafe-nvda-app-reel/` (mismo clip del café, mismo montaje y misma réplica de la app), con XAU/USD.
Histórico real de Yahoo (`GC=F`) hasta 09-12-2026 (3.801,80; mínimo previo 3.425,20). Logo: moneda dorada con lingotes.

## Ruta (paradas de ~0,73 s)
4.080 → 3.520 → lateral → 3.280 (rompe el mínimo de 3.425, marca B) → 4.050 → 3.760 → lateral → 4.700 → 4.350 → 5.250
→ 4.800 → lateral → 4.560 (rompe el rango) → 5.900 → 5.450 → 6.500 → lateral → 5.980 (rompe el rango) → 7.200 → 6.750
→ 7.850 → lateral → 7.420 → **8.500** (febrero 2028) → se aleja la gráfica entera.

Rehacer: `python3 grafica/generar_datos.py grafica && node grafica/grabar.js $PWD/grafica all` y copiar `grafica/chart.mp4` a `assets/`.
