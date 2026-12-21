# Reel: ¿Satoshi moverá sus bitcoins? (respuesta de Adam Back)

- **Bruto:** Drive `1txM6kMSuClTV3xFkParzvR9yVPM2P7hd` (1728x3072, 25 fps, 51,4 s). Tú a pantalla completa.
- **Vídeo final:** `reel_satoshi_adam_back.mp4` (en Drive, no en el repo).

## Qué lleva
- Cara a pantalla completa, sin zoom, con seguimiento horizontal (`face.json`).
- Tarjetas de cristal bajo la barbilla, sincronizadas con los cortes del propio bruto (1.56, 8.08, 26.16, 32.28, 42.68, 46.04): +1 millón de BTC, Adam Back, MOVER ≠ VENDER, MIEDO: QUE VENDA, SI LAS PROTEGE…, CONFIANZA TOTAL.
- Captura del tweet de Adam Back de 12,4 a 26 s, con subrayados en amarillo cuando lees cada frase ("i think he'll move them", "he's dead, or burned his keys", "pure speculation").
- Subtítulos de 3 palabras con palabras clave en color; CTA de seguir/guardar al final.

## Cómo regenerar
1. Poner `assets/face.mp4`: bruto a 1556x2766, 30 fps, smpte170m, 1,2 s de cola y corrección suave de color
   `eq=contrast=1.06:saturation=1.18:gamma=0.96,colorbalance=rs=0.02:bs=-0.02:rm=0.02:bm=-0.02`.
2. `python3 gen.py` → `index.html`.
3. `hyperframes render --video-frame-format png -o visual.mp4 .`
4. `mezclar_audio.py --original voz.wav --render visual.mp4 --sonidos sonidos.json ...`

## v2 (correcciones)
- Quitada la tarjeta "CONFIANZA TOTAL".
- Logo real de Bitcoin en la tarjeta "+1 MILLÓN DE BTC".
- La pregunta del tweet ("What do you guys think… Satoshi's coins?") se subraya en rojo cuando dices "la pregunta" (13,5 s).
- Color: estaba pálido; corrección suave (un poco más de contraste, saturación y calidez).
