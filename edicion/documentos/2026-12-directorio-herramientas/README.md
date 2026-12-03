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
