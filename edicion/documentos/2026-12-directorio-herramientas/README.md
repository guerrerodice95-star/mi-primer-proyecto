# PDF "Directorio de herramientas" (versión corta, diciembre 2026)

`Directorio_Herramientas_The_Cryptons.pdf`: A4, 5 páginas (antes 9). Mismo estilo que el original (negro, dorado, Cinzel + Archivo).
- **Portada** sin fecha ni nombre ("IVNN"); leyenda GRATIS / FREEMIUM / DE PAGO y "cómo usarlo" en dos líneas.
- **Págs. 2–4:** las 36 herramientas en 6 categorías; cada una con nombre, enlace, etiqueta y una frase. Fuera: precios, "úsalo para",
  "precio verificado", orden de trabajo, tabla resumen y combinaciones recomendadas.
- **Pág. 5 · The Cryptons VIP** (página de venta): titular "No necesitas ser experto para invertir bien", cifras (+2.500 alumnos, 4 clases
  en directo/semana, +15 h grabadas, contacto ~24 h), qué recibes, "por qué ahora" con datos reales de BTC (−51 % desde máximo;
  suelo 2018 3.237 $ → máx. 2021 67.567 $ ×21; suelo 2022 15.787 $ → máx. 2025 124.753 $ ×7,9 · Yahoo Finance), 4 testimonios reales
  (sin nombres ni emails), enlace a los testimonios en vídeo (youtu.be/MxZPLqH51j0) y botón a **t.me/thecryptonsVIP** con
  "escribe VIP y te regalamos un descuento especial por venir desde el PDF". Aviso legal al pie.
Regenerar: `python3 build.py && node topdf.js Directorio_Herramientas_The_Cryptons.pdf`.

v2: **testimonios con capturas reales** de Telegram (`tes/s1–s4.jpg`) en vez de tarjetas de texto, con los emails, usuarios, códigos de
invitación y QR **difuminados**; tarjeta "Mira más testimonios en vídeo". **Botón con aspecto de botón**: píldora dorada con relieve y halo,
icono de Telegram, "QUIERO ENTRAR AL VIP", pastilla "PINCHA AQUÍ →" y un cursor encima; texto previo "👇 Pincha en el botón y escríbenos VIP".

## Versión para alumnos VIP
`Directorio_Herramientas_The_Cryptons_VIP.pdf`: 4 páginas, **sin la página de venta del VIP** ni enlaces a Telegram/descuento;
en la portada pone "Material exclusivo para alumnos de The Cryptons VIP". Regenerar: `python3 build_vip.py && node topdf_vip.js Directorio_Herramientas_The_Cryptons_VIP.pdf`.
Ahora con **3 regalos** (págs. 5–7, `extra_pages.py`):
1. **Checklist antes de comprar cualquier cripto**: 10 preguntas con casilla, la herramienta del directorio donde mirarlo y la bandera roja
   (umbrales orientativos), más "Mi plan antes de pulsar comprar" para rellenar.
2. **Mis 5 favoritas y cómo las uso**: TradingView, Coinglass, DefiLlama, DexScreener y Arkham, con "para qué la uso" y "mi truco".
   **Pendiente de que Unai confirme la lista y los textos** (escritos en su voz, propuestos).
3. **Cómo detectar un rug en 2 minutos**: DexScreener → RugCheck → Bubblemaps → Solscan (30 s cada uno), semáforo verde/amarillo/rojo y aviso.

Quitada la página 7 (guía anti-rug) a petición de Unai: el PDF VIP queda en 6 páginas (directorio + checklist + 5 favoritas). La guía sigue en `extra_pages.py` (`rug()`) por si se recupera.
