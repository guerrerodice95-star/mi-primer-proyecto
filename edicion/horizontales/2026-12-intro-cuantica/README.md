# Intro YouTube "La amenaza cuántica y Bitcoin" (diciembre 2026)

1920x1080, 14,08 s, sin subtítulos. Bruto en Drive: id `1rDObfmXPGXv_HS6tDWqeoWxlojsYyNVc` (3840x2160). Colores de la persona sin tocar
(sin filtro, bt709, `--video-frame-format png`).

| Segundo | Tipo | Contenido |
|---|---|---|
| 0–2,3 | Pantalla completa | "*los ordenadores* CUÁNTICOS ⚛️" |
| 2,36–2,95 | Corte seco | "*van a acabar con* BITCOIN" |
| 3,0–8,1 | Lateral (titulares a la izq.) | 4 capturas reales de titulares que mandó Unai, apilándose en "titular tras titular… medios" |
| 9,55–10,4 | Corte seco | "*meternos el* MIEDO 😨" |
| 10,5–14,08 | Cristal delante | Tarjeta estilo CoinMarketCap del Fear & Greed: de 50 a **4 · Miedo extremo** (dato real 9/12/2026) y "📉 MÍNIMO HISTÓRICO · 2 de 100 · 5 dic 2026" (mínimo de toda la serie de CMC, desde jun-2023; `datos/`) |

v2: arreglado un fallo del render (al principio se veían a la vez textos de otros momentos). Los renders van en paralelo y cada trozo
salta a su tiempo; cuando la entrada y la salida de una palabra clave animaban la misma propiedad del mismo elemento, al saltar hacia atrás
se quedaba visible. Ahora la entrada va en un elemento y la salida en su contenedor (una animación por elemento).

v3: **sin zooms** (Unai: "los saltos de zoom van a trompicones, no me cambies zooms"). Encuadre fijo a 1,06; solo queda el desplazamiento lateral para los titulares.

v4: color de piel idéntico al bruto. El bruto no lleva etiqueta de color (los reproductores lo leen como BT.601); `cam.mp4` se etiquetaba
bt709 y el navegador lo aclaraba un poco. Ahora `cam.mp4` se codifica con `-color_primaries smpte170m -color_trc smpte170m -colorspace smpte170m`
(comprobado: cara RGB 98/64/55 en el bruto frente a 97/62/54 en el render).
