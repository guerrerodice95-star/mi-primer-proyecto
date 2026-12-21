# Guía de estilo — TheCryptons (@TheCryptons_)

Lo que le gusta a Unai, aprendido de sus correcciones. **Leer antes de editar cualquier video.**

## Marca

- **Colores:** dorado `#C9A54C` (brillo `#F0D488`, sombra `#8A6D2A`) sobre negro cálido `#0B0A08` / `#16130D`.
- **Logo:** `marca/logo-tc.jpg` (TC dorado sobre negro).
- **Tipografías** (en `marca/fonts/`): Inter 800/900 para lo fuerte; Instrument Serif *cursiva* para dar contraste ("*si te interesa…* **SÍGUEME**").
- **Tono:** Bitcoin explicado fácil, cercano, sin humo ("sin pelotazos ni Lamborghinis alquilados").

- **Color de cámara: sin filtros, el color de piel tal cual** ("tampoco toques el color de piel"). Antes se usaba
  `contrast(1.08) saturate(1.05) brightness(1.06)` y se probó otro ajuste con menos naranja: ya no. Ver "No cambiar el color de la persona" en `COMO-EDITAR.md`.
- **Vídeos "naturales" (los de fotos, con luz de exterior): no tocar su color.** Si solo hay que poner gráficos encima, montarlos sobre el bruto
  original sin filtro (ver `COMO-EDITAR.md`, "Gráficos encima sin tocar la imagen"). Ejemplo: `verticales/2026-11-titulares-miedo-trozo/`.
- **Excepción: bruto que sale pálido / lavado** ("arregla un poco el color, se ve muy pálido. Pero no te pases"): corrección suave en ffmpeg
  al preparar el clip, nunca filtro CSS: `eq=contrast=1.06:saturation=1.18:gamma=0.96,colorbalance=rs=0.02:bs=-0.02:rm=0.02:bm=-0.02`
  (un pelín más vivo y cálido). Ejemplo: `verticales/2026-12-satoshi-adam-back-reel/` v2.
- **Tweets en pantalla:** subrayar cada frase cuando se lee; la pregunta a la que se responde, en **rojo**; la respuesta, en amarillo.

## Ritmo y cantidad de efectos

- **Estilo "yapping" orgánico.** La base es Unai hablando a cámara a pantalla completa. Pocos gráficos.
- **Gráficos solo si aportan información real** (una cifra, quién es, un concepto visual). Ejemplos que le gustaron: gráfico de velas al inicio, rótulo "UNAI · En Bitcoin desde 2018", red de personas + contador "+50.000", tarjeta final de seguir.
- **No le gustaron:** nubes de palabras, maquetas de perfil, cronómetros, tachados animados. Demasiado "motion".
- **"Sin mucha parafernalia"** = cara + gráfico + subtítulos y, como mucho, un contador o dato pequeño; nada más. Ejemplo: `verticales/2026-12-matan-bitcoin-6-veces-reel/`.
- **Subtítulos en una franja (pantalla partida): centrados en vertical en la franja**, no pegados arriba.
- **Pantalla partida (persona arriba, gráfico/vídeo abajo): siempre un poco de aire** (franja del color del fondo, ~60–70 px) encima del título o la cabecera del gráfico, que no quede pegado al corte.
- **Gráficos grabados (TradingView):** nunca bandas negras al lado; eje de precios pegado al borde y lo que sobre, del mismo color que el fondo del gráfico.
- **Velas realistas:** aunque la tendencia sea alcista hay velas rojas (y verdes en las caídas). Si hay referencia, copiar su estructura vela a vela. Gráfico sin marco/tarjeta, flotando sobre el fondo.
- **Reels explicativos con gráfico:** "moderno pero CLARO". Animaciones a ritmo tranquilo (nada de movimientos muy rápidos), velas verdes = subida y rojas = bajada, círculos y flechas señalando lo que se nombra. Gancho: mostrar el resultado final al principio y luego explicar.
- Cuando pide "cara" en un momento clave de un reel con pantalla partida, quiere **cara a pantalla completa** (no un zoom dentro de su ventana).
- **NO hacer zooms de cámara (ni cortes secos de zoom ni acercamientos) salvo que Unai los pida expresamente**: le parecen "a trompicones". Encuadre fijo; para dar ritmo, cristales/textos o el lateral.
- (Antiguo, ya no) **Ritmo:** zooms de **corte seco** (jump cuts) en frases fuertes, no zooms con rebote. Zoom lento continuo entre cortes.
- **El zoom de corte entra en la pausa de antes de la frase** (medida con la energía del audio), nunca cuando ya ha empezado a hablar.
- **No encadenar zooms de corte muy seguidos** (menos de ~2 s entre ellos, y menos aún acercar-alejar-acercar): se ven como "trompicones". Mejor un corte y luego acercamiento suave.
- **"Segundo ángulo":** se puede simular con un primer plano cerrado (corte seco) en una parte poco importante. No se inventan ángulos con IA.

## Encuadre (muy importante)

- **Poco aire arriba.** No quiere ver techo. Con la persona sola a pantalla completa, la cabeza cerca de la parte superior (respetando la barra de Instagram, ~200 px).
- **En pantalla partida** (gráfico arriba, persona abajo): la parte de arriba de la cabeza empieza justo donde está el subtítulo. Sin hueco entre gráfico y cabeza.
- **No acercar demasiado** a pantalla completa: si se ve solo la cara (sin hombros) está mal. Con brutos 1728 de ancho mostrar ~1.100–1.200 px de ancho de origen; si queda hueco abajo, usarlo para rótulos y subtítulos.
- **Nada de huecos vacíos:** si al principio solo habla (aún no explica el gráfico), va a pantalla completa con motions de cristal; el gráfico entra cuando lo usa.
- **El final del reel, con la cara a pantalla completa** (sin margen ni franja abajo).
- **Todos los reels llevan el CTA final** (pastilla Seguir → Siguiendo + Guardar), también los de tarjetas sin voz ("falta el cta final"): en los últimos ~2,75 s, debajo del texto de la última tarjeta. Ejemplo: `verticales/2026-12-ceos-infidelidades-reel/` v2.
- Si el bruto trae zooms a saltos, compensarlos para que el movimiento sea suave (sin "tirones").
- **Primer plano:** cara centrada y cabeza completa (sin cortar el pelo).
- **La cabeza siempre en el centro horizontal.** Si se mueve en el plano, usar seguimiento de cara (`herramientas/seguir_cara.py`, 10 muestras/s, suavizado 0,5 s) en vez de un encuadre fijo.
- Comprobar el encuadre con capturas en varios segundos antes de renderizar: la cara se mueve.
- **Margen lateral:** Instagram recorta un poco los lados al subir; dejar todo el texto y los gráficos a ≥ 60 px de los bordes izquierdo y derecho.
- Si el bruto viene con franjas negras, recortar la imagen útil (`ffmpeg cropdetect`) y pegar la cabeza arriba del todo (sin fondo encima).

## Noticias e imágenes reales

- **Las capturas (tweets, noticias) nunca tapan la cara**: debajo de la barbilla, y si chocan con los subtítulos, se bajan los subtítulos mientras salen.
- Cuando hable de una noticia: **captura real** del medio (mejor estadounidense: NYT, CNBC…) y **subrayar** las frases mientras las dice.
- Fotos reales de personas (Wikimedia Commons), no las mismas que la referencia. No inventar fotos ni titulares.
- Si un dato es una sospecha (p. ej. "espía"), en pantalla poner "presunta" / "según…".
- Le gustan los guiños de sonido tipo "inicio de sesión" y "error" de Windows en ganchos (versiones sintetizadas, `sonidos-extra/`).
- Menos desplazamientos de cámara: la mayoría del vídeo a pantalla completa con tarjetas abajo; pantalla partida solo para capturas/fotos grandes; 3D a pantalla completa ocultándole cuando lo pida.

- **Palabras clave en horizontal:** que nunca se salgan de los márgenes (≥ 60 px). Si la frase es larga, en dos líneas (serif arriba, caja abajo).
- **Sin confeti** (ni en "enhorabuena").
- Cuando hable de "aquí ya lo avisamos", enseñar el canal de YouTube real (solo vídeos completos, sin shorts) con portadas y fechas marcadas.

## Subtítulos

- Palabra por palabra: la palabra que suena en blanco, las siguientes apagadas.
- Estilos mezclados según el significado: **dorado** (palabras clave), **subrayado animado**, *serif cursiva* (contraste/emoción), **caja dorada** (golpes fuertes: "NADA", "clic", "2018").
- Nunca encima de la cara. En pantalla completa van a la altura del pecho; en pantalla partida, entre el gráfico y la cabeza.
- Corregir errores de la transcripción automática (ej. "ve las" → "velas").

## Sonido

- **Pocos efectos y bajos.** La voz manda.
- **Nada de "pum" (sonido `impact`): le resulta agresivo**, también en los zooms. Para los zooms de corte usar `swish` (suave, con aire) a volumen bajo, o nada.
- Solo: whoosh muy bajo en cambios de plano, clics donde hay un clic en pantalla, contador y "ding" suave en momentos clave.
- Volumen final normalizado a -14 LUFS.
- Música solo si la pide. Si no aporta una pista, **música original sintetizada** (sin copyright), siempre por debajo de la voz.
- **Intros "épicas" sin cara:** texto blanco sobre negro con degradado desde el centro, frase palabra a palabra y firma (nombre + por qué es conocido). En la intro de YouTube se cortó su voz en los nombres; **en el reel prefirió leerlos él** (no cortar): preguntar o dejar su voz. Ejemplo: `horizontales/2026-12-intro-2027-citas/`.

## Versiones para Trial Reels

- Cuando un reel funciona, hacer variantes que Instagram vea como distintas: cambiar **el primer fotograma y los primeros segundos** (reordenar para empezar por el resultado), **el layout** (gráfico arriba/abajo), **el estilo de subtítulos** y la forma del gancho. No voltear la imagen (el logo TC sale al revés) ni limitarse a cambiar velocidad/color.

## Miniaturas de YouTube

- 1280x720. Cara de Unai recortada de un fotograma expresivo del bruto, texto gigante con contorno (2–3 palabras), moneda/logo grande con brillo,
  gráfico real detrás y flecha. Hacer 2 versiones (A/B). Ver `miniaturas/`.
- Prefiere **su cara a la izquierda** y el texto a la derecha.
- **Persona integrada, no pegada al borde** ("la has ladeado mucho"): a ~100 px del borde, con la luz del fondo en los bordes y los cortes de la foto fundidos.
- Si el tema da miedo (crash, caída), **cara de miedo de verdad** (cejas arriba, ojos abiertos, boca de susto), no seria. La que le gusta: **ojos muy abiertos, boca abierta y manos en las mejillas** (la de su miniatura "BITCOIN HA HECHO SUELO"). Ejemplo: `miniaturas/2026-12-crash-2027/` v4.
- **Color de su cara casi natural:** nada de subir brillo/contraste/saturación ("se ve pálido"); como mucho **un poco de moreno**
  y un pelín de contraste (×1,05), como en la v4 de `miniaturas/2026-12-mismo-miedo/`. Para que destaque, un resplandor suave detrás
  y un filo de luz discreto, no fuerte ("que no brille tanto"). Ejemplo: `miniaturas/2026-12-mismo-miedo/` (v3).

## Formatos

- **Vertical (Reels/anuncio Meta):** 1080x1920, 30 fps. Objetivo habitual: seguidores. Cierre preferido: persona a pantalla completa y abajo una **pastilla blanca flotante estilo Instagram** (sin fondo) con su foto de perfil (`marca/foto-perfil-instagram.png`), @TheCryptons_, "Seguir" → "Siguiendo" y botón Guardar.
- **Horizontal (YouTube):** 1920x1080. Ver `horizontales/README.md`.

## Horizontal (YouTube)

- **Sin subtítulos.** Como mucho alguna palabra clave abajo ("NO LLEGAS *a fin de mes*").
- Que sea **atractivo**: gráficos con datos (tarjeta con contador, barras) en el lado izquierdo, con la persona desplazada a la derecha, y vuelta a pantalla completa.
- Mismos colores dorado/negro que los reels, para que el canal y los reels se vean iguales.
- **Combinar dos tipos de motion** (no abusar de uno): *lateral* (persona desplazada, gráfico al lado) y *delante en cristal* (glass legible encima, cámara quieta, la persona se sigue viendo detrás; p. ej. comentarios de redes que saltan). Ejemplo: `horizontales/2026-11-bajada-redes/`.
- Su grabación ya tiene la cabeza pegada arriba: los zooms crecen hacia abajo (origen arriba) para no cortar más pelo.
