# Reel café "Mismo Bitcoin, misma entrada" (diciembre 2026)

Vertical 1080x1920, 45 s. Formato café: Unai con el café arriba (bruto Drive `1MHeyMtb5FSqnujWRUc3380nlhV7Qu3pY`, desde 6,7 s,
conversión de color por RGB → BT.601) y abajo (600–1920) la animación.

Original: reel en inglés de Zetoshi Explain (https://www.instagram.com/share/DaWqi4wzK), solo música y textos en inglés pegados a
los peones y al gráfico. Como los textos se mueven, **se ha recreado la animación entera en español** (`animacion/anim.html`, canvas
dibujado fotograma a fotograma; `node animacion/grabar.js all` → `anim.mp4` 1080x1320, copiar a `assets/chart.mp4`):
- Misma historia y ritmo: moneda → dos peones a 100.000 $ ("MISMO BITCOIN. / MISMA ENTRADA.") → "EL MERCADO SE DA LA VUELTA." →
  "ALGUIEN VENDIÓ. / GANA EL PÁNICO." (vende a 70.000 $, línea de EFECTIVO) → "SIGUES AGUANTANDO… / SIGUES CREYENDO…" (−66 %) →
  "PERO ENTONCES…" → subida verde a 300.000 $ → "MISMA OPORTUNIDAD. / DISTINTA MENTALIDAD." → vista general con la tabla
  (ALGUIEN −30 %, TÚ +200 %) → "NO DEJES QUE EL FUD DECIDA POR TI. MIRA EL PANORAMA COMPLETO. LA PACIENCIA ES LA CLAVE".
- Toques nuestros: dorado de marca (subrayado final, "DISTINTA MENTALIDAD", borde de la tabla), cifras en formato español (100.000 $),
  firma final "@TheCryptons_" + aviso "Escenario hipotético…" y crédito pequeño "Idea original: Zetoshi Explain".
- Primer fotograma con la moneda (portada). Marca de agua "@TheCryptons_" al 5 % (blanca, fondo oscuro). Pastilla de Instagram al final.
- Audio: la música del reel original, normalizada a −14 LUFS.

## v2 · fluido (pedido: "no lo siento fluido, se siente a saltos")
Antes la cámara y los peones avanzaban de escalón en escalón (cada 0,2 s = 6 fotogramas quietos). Ahora la posición es continua entre
escalones (el escalón nuevo crece poco a poco) y todo va a **60 fps** como el original: `grabar.js` a 60 fps y
`hyperframes render --fps 60`. Comprobado: ningún fotograma repetido en las partes con movimiento.

## v3 · se ven los dos todo el rato (pedido de Unai)
- Tras la venta, la cámara **encuadra a los dos peones**: "alguien" se queda en plano a 70.000 $ (línea de EFECTIVO) mientras "tú"
  sigue bajando, y luego se ve a los dos durante la subida (antes "alguien" salía de cuadro).
- "VENDIDO" → "😊 CONTENTO DE HABER VENDIDO" (desde 13,4 s) → "😊 CONTENTO CON SUS 70.000 $" durante la subida.
- "Tú": "SIGUES AGUANTANDO." en la caída y "🤑 AGUANTASTE Y TE HAS FORRADO" al pasar de 200.000 $.
- Etiquetas con fondo oscuro sólido (se leen aunque pase el gráfico por detrás) y sin salirse por los lados.
