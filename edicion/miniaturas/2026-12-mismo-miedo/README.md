# Miniatura "MISMO MIEDO" (diciembre 2026)

1280x720 (`miniatura_mismo_miedo.png`). Parte de la portada que hizo Unai y la hace más llamativa:
- **Unai**: recortado con BiRefNet de su portada original (solo la persona) y realzado: contraste ×1,28, color ×1,18, brillo ×1,06, nitidez ×1,6 y sombras un poco levantadas.
  **Borde de luz más amplio**: resplandor rojo ancho (desenfoque 70 px) + otro más cercano (22 px) + un filo claro (`glow.png`, `rim.png`).
- **Gráfica más alcista**: mínimos cada vez más altos (2018 → 2020 → 2022 → 2026) y máximos cada vez mayores, subidas en verde con flecha y
  bajadas cortas en rojo; después de 2026, flecha verde discontinua hacia arriba con "?".
- **Calaveras 💀** en los círculos de cada mínimo (pedido de Unai).
- Título "MISMO" blanco + "MIEDO" rojo en Anton con contorno negro; fondo rojo oscuro con humo y viñeta.
Regenerar: `node shot.js miniatura_mismo_miedo.png` en esta carpeta.

v2 (`miniatura_mismo_miedo_v2.png`): **la persona brilla menos** (resplandor al 55 %, filo claro al 35 %, sin el halo blanco y brillo 0,95)
y **el hombro izquierdo entero**: en la v1, al limpiar un resto de la gráfica antigua junto a la mano, se recortó por error una franja
vertical del hombro; ahora la limpieza solo afecta a la zona de arriba (y < 680 px del original).

v3 (`miniatura_mismo_miedo_v3.png`, la buena): Unai con **su color original** (`person_orig.png`, sin contraste/color/brillo añadidos; "seguía pálido").
Comprobado: media RGB de la cara 163/98/84 frente a 164/100/85 en su portada. Resplandor rojo y filo de luz suaves como en la v2.

v4 (`miniatura_mismo_miedo_v4.png`, la elegida): sobre su color original, **un poco de moreno** (tonos medios −7 % de luz, verde −3,5 %,
azul −8 %, saturación ×1,05) y **un pelín de contraste** (×1,05). `person_tan.png`.
