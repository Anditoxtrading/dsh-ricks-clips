# Ricks Clips Storytime 3D — super skill

Genera videos cortos verticales estilo Ricks Clips (@RicksClips3000) **por
código** (three.js + render por fotogramas + ffmpeg), desde el guion hasta
el MP4 final con voz, subtítulos palabra por palabra, SFX y música.

## Qué hay aquí

- `SKILL.md` — la skill completa: fórmula narrativa, especificación
  visual medida, método Bookshelf, flujo de trabajo en 10 pasos, números
  de referencia y lista de control.
- `references/` — las fuentes: análisis del top 20 (2026-11-19),
  análisis visual fotograma por fotograma (2026-11-25, 1.883 fotogramas),
  informe completo del video de Bookshelf
  (https://www.youtube.com/watch?v=87qq6Mzz2D8), especificación técnica,
  métricas y script de medición.
- `templates/` — guion, brief y `scene-plan.json` (schema).
- `code/starter/` — esqueleto three.js (rig, cara, mundo, luz, cámara,
  subtítulos, render) + script de QA `check-output.py`. Es un punto de
  partida funcional, no un motor terminado: `render.js` falla con un
  error claro hasta que se implementa el dibujado 2D.
- `examples/arbol-instinto/` — ejemplo completo trabajado (guion de
  223 palabras + extracto de plan de escenas).

## Uso

Pégala en la carpeta de skills de tu IA programadora (Claude Code,
Claude, etc.) y pídele un video con un tema: ella sigue `SKILL.md`
paso a paso. Empieza por el brief: modo **FIEL** (Ricks real, medido)
o **MEJORADO** (método Bookshelf, con cara por fotogramas y mundo
reactivo).

## Honestidad sobre las fuentes

- La skill de pago de Bookshelf ($9 / $9,99 en Skool) **no se compró** y
  nada de su contenido está aquí. Solo se usa lo que el video público
  muestra y dice, con timestamps y citas.
- El canal Ricks Clips no ha publicado su flujo de producción. Esta
  skill **reconstruye** el estilo con mediciones, no revela su flujo real.
- Donde el método Bookshelf y el Ricks real divergen (cara por fotograma,
  parpadeo, walk cycle), la skill lo marca y el modo FIEL manda.
