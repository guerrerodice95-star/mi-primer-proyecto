# Reel "Fibonacci: Bitcoin, S&P 500 y Nasdaq" (diciembre 2026)

Vertical 1080x1920, 93,3 s. Brutos Drive: cara `1AOwwVRfxEKijOmbhdM-Hx2Tg8gjTZ5c2` y pantalla `11b7Cu06Qvrdsp9j3Cr43jI_4UazUu4Oh`
(los dos 3840x2160, 92,08 s, sincronizados).
- **Cara (0–720)**: `crop=3840:1934:0:30` → 1430x720 con seguimiento de cara (ventana 1080). **Zoom solo al principio**, en
  "quién pudiera ahora comprar Bitcoin en esos puntos": corte seco a ×1,22 en la pausa (5,55 s), acercamiento suave y vuelta en 8,5 s.
- **Subtítulos** palabra a palabra centrados en la franja 720–856 (números en caja dorada: 3.200, 0,5, 14.600, 4.800, 6.170, 22.800…).
- **Pantalla (860–1740)**: TradingView sin barra de herramientas ni **los semicírculos de colores del margen derecho**
  (`crop=3610:2160:130:0`). **Zooms suaves** (0,8 s) a cada zona que nombra: mínimo 2018–19, 0,5 Fibo ≈ 14.600, zona de suelo actual,
  4.800 y 6.170 del S&P, 0,5 y 22.800 del Nasdaq; vuelve a vista completa entre medias. Chip del gráfico (BITCOIN / S&P 500 / NASDAQ 100)
  y etiqueta dorada/verde con el dato de cada zoom. Swish muy bajo en cada zoom.
- Final: 1,2 s congelados + pastilla de Instagram. Sin filtro de color (BT.601), audio −14 LUFS.
Regenerar: `python3 gen.py` → render `--video-frame-format png` → `mezclar_audio.py` con `sonidos.json`.

## v2 · sin trompicones al principio y "quién pudiera…" a pantalla completa
- Antes, en 3 s había tres saltos: el zoom a la cara (5,55 s), la vuelta (8,5 s) y **un corte que ya trae el bruto en 8,6 s**.
  Ahora "quién pudiera ahora comprar Bitcoin en esos puntos" va con **la cara a pantalla completa** (`facefull.mp4`,
  `crop=1216:2160:1330:0` del bruto 4K → 1080x1920): entra en la pausa (5,76 s) y vuelve a la pantalla partida justo en el
  corte del bruto (8,6 s) → un solo salto a cada lado. Sin zoom de cara.
- Subtítulos a la altura del pecho en ese tramo (grupos partidos en los cambios de plano). El chip y la etiqueta del gráfico se ocultan mientras dura.
- El bruto trae más cortes suyos (25,3 · 42,0 · 46,1 · 60,6 · 70,8 · 82,4 s); en 46,1 / 60,6 / 70,8 coinciden con el cambio de gráfico.
