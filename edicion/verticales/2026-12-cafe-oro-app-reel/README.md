# Reel café + gráfica del oro estilo app (diciembre 2026)

Igual que `../2026-12-cafe-nvda-app-reel/` (mismo clip del café, mismo montaje y misma réplica de la app), con XAU/USD.
Histórico real de Yahoo (`GC=F`) hasta 09-12-2026 (3.801,80; mínimo previo 3.425,20). Logo: moneda dorada con lingotes.

## Ruta v3 (paradas de ~0,73 s)
Hasta el techo de 4.700 igual que la v2: 4.080 → 3.520 → lateral → 3.280 (rompe el mínimo de 3.425, marca B) → 4.050 → lateral
→ 3.620 (mínimo más alto) → lateral → 4.700 → lateral.
Desde ahí sigue la forma que dibujó Unai: 3.950 (mínimo más alto) → suelo lateral → 5.550 → 5.200 → 5.880 → 5.060 → 6.400 → lateral
→ 6.850 → 6.070 → 6.650 → lateral largo → 6.500 → lateral → 7.300 → 7.150 → **8.500** (junio 2028) → se aleja la gráfica entera.

Rehacer: `python3 grafica/generar_datos.py grafica && node grafica/grabar.js $PWD/grafica all` y copiar `grafica/chart.mp4` a `assets/`.
