# Cómo edita Claude los videos (parte técnica)

Los videos se montan como una página HTML animada con GSAP y se convierten en MP4 con
[HyperFrames](https://hyperframes.heygen.com). No se usa CapCut.

## Antes de empezar (una sola vez por entorno)

**Dominios permitidos** en *Network access → Allowed domains* del entorno de Claude:

```
drive.google.com
drive.usercontent.google.com
docs.google.com
*.googleusercontent.com
huggingface.co
*.huggingface.co
*.hf.co
www.instagram.com
instagram.com
*.cdninstagram.com
```

(Deja marcada la casilla *Allow package managers*.)

**Instalación en la sesión:**

```bash
pip install faster-whisper soundfile gdown yt-dlp "opencv-python-headless<5"
cd edicion && npm i hyperframes@0.8.183
npx hyperframes browser ensure
```

## Flujo de trabajo

1. **Bajar el video** de Drive (compartido con "cualquier persona con el enlace"):
   `gdown ID_DEL_ARCHIVO -O carpeta/`. Los videos NO se suben a GitHub (pesan demasiado).
2. **Referencias de Instagram:** `yt-dlp -o ref.mp4 URL_DEL_REEL` y sacar fotogramas con ffmpeg.
3. **Transcribir:** `python3 herramientas/transcribir.py video.mp4 transcripcion.json`
4. **Crear el proyecto** copiando la plantilla más parecida (`verticales/…` u `horizontales/…`),
   y convertir el video a `assets/cam.mp4` a 30 fps con keyframes frecuentes:
   `ffmpeg -i original.mp4 -vf fps=30 -c:v libx264 -crf 17 -g 15 -pix_fmt yuv420p -an assets/cam.mp4`
   (sin escalar: la resolución extra sirve para los zooms).
5. **Editar `index.html`**: subtítulos (lista `G` con palabra, segundo y estilo), cámara (`// camera path`),
   gráficos. Revisar con `npx hyperframes lint` y capturas:
   `npx hyperframes snapshot --at 1,5,10 --no-end -o capturas/`
6. **Renderizar** (unos 5 minutos para 35 s): `npx hyperframes render -f 30 -q high -o render/visual.mp4`
7. **Sonido:** `python3 herramientas/generar_sfx.py sfx/` una vez, editar `sonidos.json` y
   `python3 herramientas/mezclar_audio.py --original original.mp4 --render render/visual.mp4 --sonidos sonidos.json --sfx sfx/ --salida final.mp4`
   Si solo cambian los sonidos, no hace falta volver a renderizar.

## Problemas conocidos

- Si el original ya trae cortes y se cambia el encuadre en cada corte, medir el fotograma exacto del corte en el
  `cam.mp4` a 30 fps (`ffmpeg -i assets/cam.mp4 -vf "select='gt(scene,0.15)',showinfo" -f null -`) y poner el
  `tl.set` de cámara ~1/2 fotograma ANTES del corte. Si va después, el plano nuevo sale 1–2 fotogramas con el
  encuadre del anterior y se nota un "salto raro".

- Subtítulos: la animación de entrada de un grupo no puede durar más que el propio grupo (`min(0.18, e - s)`); si no, el
  `tl.set(opacity 0)` llega antes de que acabe y la palabra se queda pegada en pantalla (pasó con grupos de 1 palabra corta).
- `cdn.jsdelivr.net` está bloqueado: GSAP y las fuentes van en local (`herramientas/vendor/`, `marca/fonts/`).
- `npx hyperframes init` intenta bajar "skills": usar `HYPERFRAMES_SKIP_SKILLS=1`.
- faster-whisper falla abriendo archivos con algunas versiones de PyAV: `transcribir.py` ya lo evita.
- El linter de HyperFrames da error si un elemento tiene `transform` en CSS y GSAP lo anima: poner la
  transformación inicial con `gsap.set`.
- Al reordenar o recortar frases, no cortar con los tiempos de la transcripción (cortan la primera letra): buscar el silencio real midiendo la energía del audio (ventanas de 10–20 ms) y cortar ahí, con fundidos de ~10 ms.

## Gráficos encima sin tocar la imagen

Al pasar por el navegador, un bruto sin etiquetas de color (lo normal en los de Unai) cambia un poco de tono. Si pide que no se toque su imagen:
renderizar **solo los gráficos** con fondo transparente (`hyperframes render --format mov`, ProRes 4444 con alfa; sin `<video>` y con
`background: transparent` en `html, body`) y ponerlos encima del bruto con ffmpeg (`overlay`, misma resolución y fps del bruto). Ejemplo y comando
en `verticales/2026-11-titulares-miedo-trozo/README.md`.

## Textos que aparecen donde no toca en el render

El render va en paralelo y cada trozo salta a su segundo. Si un mismo elemento tiene dos animaciones sobre la misma propiedad
(p. ej. `fromTo` de opacidad para entrar y `to` de opacidad para salir), al saltar hacia atrás puede quedarse visible fuera de su momento.
Solución: **una animación por elemento y propiedad** (entrada en el elemento, salida en su contenedor). Comprobar siempre el primer segundo
del vídeo renderizado, no solo las capturas de `snapshot`.

## Vídeo que entra a mitad: negro en su primer fotograma

Un `<video>` que empieza a mitad de la composición puede salir vacío en su primer fotograma (se ve lo de debajo; si debajo hay negro,
un fogonazo negro). Arrancarlo 2 fotogramas antes con el primer fotograma repetido (`tpad=start_mode=clone:start_duration=0.0667`)
y comprobar el brillo del render fotograma a fotograma en ese corte.

## Cortar la voz justo antes de una palabra

Las palabras que acaban en "-te" ("veintisiete", "importante") tienen un silencio corto antes de la "t" que parece el final de la frase:
si se corta ahí, se pierde el "-te". Buscar el cierre + explosión de la "t" y cortar después de la vocal que la sigue
(energía por 20 ms + proporción de agudos > 3 kHz). Whisper no sirve para comprobarlo: "completa" el número aunque falte el final.

## No llamar "Serif" a una fuente

En `hyperframes render` una `@font-face` con `font-family: "Serif"` sale como letra de palo (sin serifa), aunque en `snapshot` se vea bien.
Ponerle un nombre propio (`"InstrumentSerif"`) y mirar un fotograma del vídeo renderizado.

## Foto pequeña para una miniatura

Si solo hay una captura pequeña, ampliarla x4 con superresolución antes de recortar: Swin2SR "real-world" en ONNX
(`https://huggingface.co/Xenova/swin2SR-realworld-sr-x4-64-bsrgan-psnr/resolve/main/onnx/model.onnx`, entrada RGB 0–1, lado múltiplo de 8).
Ver `miniaturas/2026-12-crash-2027/` v4. (GitHub raw no está permitido en este entorno; Hugging Face sí.)

## Música sin copyright

Si Unai pide música y no aporta una pista, se compone por código (numpy/scipy) para que no tenga derechos: ver `build.py` de
`horizontales/2026-12-intro-2027-citas/` (cuerdas sintetizadas, dron, latido y golpes suaves sincronizados con lo que sale en pantalla).

## No cambiar el color de la persona

Sin filtros CSS en el vídeo de cámara. Los brutos de Unai no llevan etiqueta de color y los reproductores los leen como BT.601:
al pasarlos a clip para HyperFrames, etiquetarlos igual (`-color_primaries smpte170m -color_trc smpte170m -colorspace smpte170m`)
y renderizar con `--video-frame-format png`. Si se etiquetan bt709, el navegador los aclara un poco. Comprobar comparando la cara del bruto
y del render en el mismo encuadre.
Si el bruto SÍ viene etiquetado bt709 (p. ej. el del café), convertirlo pasando por RGB antes de etiquetarlo BT.601:
`scale=1080:600:flags=lanczos+accurate_rnd+full_chroma_int:in_color_matrix=bt709,format=gbrp,scale=flags=accurate_rnd+full_chroma_int:out_color_matrix=bt601:out_range=tv,format=yuv420p`
(con la conversión directa yuv→yuv la cara salía ~2 niveles más oscura).

## Cortes que ya trae el bruto

Unai a veces graba con cortes ya hechos (quita pausas). Antes de poner un cambio de plano o un zoom, buscar esos cortes
(diferencia entre fotogramas del bruto) y **hacer coincidir** nuestro cambio con el suyo: si caen a 0,1 s se ven dos saltos seguidos
("trompicones"). Ejemplo: `verticales/2026-12-fibonacci-btc-sp-nasdaq-reel/` v2.

## Animaciones fluidas

Si algo avanza "por pasos" (velas, escalones), interpolar la posición entre paso y paso; si la cámara salta con cada paso, se nota a
tirones. Para animaciones de gráfico, renderizar a 60 fps (`hyperframes render --fps 60`) y comprobar que no hay fotogramas repetidos.

## Gráficas "de app" (réplica de grabación de pantalla)
`verticales/2026-12-cafe-nvda-app-reel/grafica/` recrea la pantalla de la app de velas (cabecera, precio, 24h, velas, volumen) para
cualquier activo y ruta de precios, con el mismo ritmo que la grabación original (avanza vela a vela y se congela ~0,73 s en cada
precio clave; al final se aleja la gráfica entera). Se dibuja en canvas y se graba fotograma a fotograma con Playwright; ver su README.
