# Especificación técnica — contratos que el código debe cumplir

Fuente de cada número: [RICKS-MEDIDO] = `02-analisis-visual.md` /
`01-formula-narrativa.md`; [BOOKSHELF] = `03-metodo-bookshelf.md`.
[INFERENCIA] donde se deduce.

## 1. Formato y render

- Salida: MP4 vertical 9:16, 30 fps. Resolución de trabajo 608×1080
  (original Ricks) o 720×1280 si el usuario lo pide; fijarla en el brief y
  no cambiarla a mitad de proyecto.
- Duración final = duración de la voz ±0,2 s.
- Render por fotogramas (frame-by-frame, no tiempo real): cada fotograma
  se compone en orden sol → sombras → personaje → mundo → cámara, y se
  guarda; luego ffmpeg une fotogramas + voz + SFX + música.
- Sin generador de video IA. Sin character sheets como única fuente de
  poses: el rig 3D es la fuente de la pose; el dibujo 2D la sigue.

## 2. Rig del personaje (esqueleto 3D)

Joints obligatorios [BOOKSHELF]: caderas, pecho, cabeza, rodillas (2),
codos (2), manos (2), pies (2). Reglas:

- Los pies quedan plantados donde pisan, sin deslizar, entre pose y pose.
  Verificación: la posición del pie de apoyo no se mueve más de 2 px
  (a 608 px) mientras está plantado.
- Rodillas y codos doblan como articulaciones reales (un solo eje de
  flexión, rango 0–140° rodilla, 0–145° codo; nunca hiperextensión).
- Las manos llegan al objeto con el que interactúan: la distancia
  mano–objeto en el fotograma de contacto es 0 (contacto visible).
- Silueta del cuerpo siempre de frente a cámara; la ropa gira con el
  personaje sobre una forma redonda invisible [BOOKSHELF].
- Poses permitidas en FIEL: discretas por plano (de pie, sentado, de
  rodillas, señalando, serrando, vertiendo, accionando manivela). No hay
  interpolación continua de marcha. En MEJORADO: interpolación continua
  entre poses clave con easing, sin deslizamiento de pies.

## 3. Cara (máquina de estados)

### FIEL [RICKS-MEDIDO]
- 6 estados: `neutral | sonrisa_dientes | ojos_cerrados_feliz |
  enfado | panico | ojos_rojos` (este último solo si el plan lo justifica;
  en el top 20 aparece una sola vez, #11).
- La cara es constante dentro de un plano: mismo dibujo de ojos/cejas/boca
  en todos los fotogramas del plano. Cambio de estado = cambio de plano
  (o de pose discreta). Sin lip-sync, sin parpadeo.
- Accesorios de expresión puntuales (máx. 1–2 por video): gota de sudor,
  rubor, líneas de velocidad, ojos rojos. Cada uno con timestamp y motivo
  narrativo en el plan.

### MEJORADO [BOOKSHELF]
- Emoción como vector continuo: cada emoción base tiene peso 0–1; la cara
  de un fotograma es la mezcla ponderada (ej. sorprendido 0,6 +
  preocupado 0,4).
- Transición de emoción: varios fotogramas; **las cejas se mueven primero
  y la boca después**; cambio de forma de ojos **escondido dentro de un
  parpadeo**; la cabeza añade **un pequeño rebote**.
- Sombreado facial: blanco puro + cell shading en un lado + highlight en
  el borde, calculado desde la posición real del sol en cada fotograma.
  De noche la cara sigue blanca y limpia.

## 4. Ropa y accesorios [BOOKSHELF]

- Rayas, botones, corbata y bolsillos se desplazan hacia el lado y se
  comprimen cerca del borde al girar el personaje.
- Luz de la escena sobre la ropa: un lado ligeramente más claro, otro más
  oscuro, brillo suave, highlight fino en el borde, líneas de pliegue
  donde la tela se arrugaría.
- Sombras de árbol/techo caen también sobre la ropa (misma sombra que cae
  sobre el suelo/personaje, proyectada sobre el cuerpo).
- Gorros y pelo: redibujados por fotograma (MEJORADO) o por pose (FIEL)
  según la inclinación de la cabeza, con sus propios highlights.
- Objetos sostenidos (sierra, volante): objetos 3D reales en la escena;
  las manos aterrizan y agarran. El objeto tiene su propio estado
  (hoja girando, termo derramado) con timestamp.

## 5. Mundo

- Construido por código, parte por parte; cada objeto es una función/clase
  con sus partes móviles: puertas, ruedas, guardarraíl (`dents: []` al
  inicio), hoja de sierra, etc. Nada descargado ni pegado.
- Textura procedural en todo: grietas y piedritas en la carretera,
  costuras en asientos, suciedad y tornillos en letreros; campos hasta el
  horizonte. Referencia de escala del video [BOOKSHELF]: terreno
  16000×16000, 90.000 briznas de hierba (ajustar a la escena; el número
  exacto no es sagrado, la densidad visible sí).
- El mundo reacciona: cada reacción es un evento con `t0` en el plan
  (surco aparece, chispas, polvo, riel doblado, coche abollado, cámara
  que tiembla) y **permanece** después de aparecer (el surco no desaparece
  en el plano siguiente).
- Un color de acento saturado por video [RICKS-MEDIDO]; paleta dominante
  oscura/terrosa en 12/17. Texto solo dentro del mundo (letreros,
  periódicos).

## 6. Luz

- Una sola fuente principal: el sol, con posición (azimut/elevación) y
  hora del día en el plan. Ciclo día → atardecer → noche con faros.
- Sombras reales en el suelo; sombras de nube suaves que se desplazan por
  los campos (deriva lenta, visible en planos generales).
- Highlights en objetos brillantes (coches, sierra, casco).
- De noche: faros iluminan la carretera, el resto queda oscuro; las caras
  siguen blancas y limpias.
- La revelación no cambia la luz [RICKS-MEDIDO], salvo efecto narrativo
  justificado en el plan (ej. fantasma en #17).

## 7. Cámara (trayectoria continua)

- Una sola trayectoria continua por video, definida por keyframes
  (posición + objetivo + FOV) con interpolación suave (ease in/out).
- Velocidad de deriva de referencia: ~55 px/s a 608 px de ancho; la
  cámara se mueve en ~81% del tiempo; ningún tramo estático dura más de
  ~2 s.
- Whip-move: aceleración breve (0,3–1,0 s) entre dos encuadres; la
  diferencia entre fotogramas sube gradualmente durante 3–10 fotogramas,
  nunca en un solo fotograma. Es la única transición permitida.
- Zoom al objeto mencionado: cuando la voz nombra un objeto/acción, zoom
  suave hacia eso y ease de vuelta [BOOKSHELF].
- Vocabulario: push-in, dolly-out, órbita, avance en perspectiva de un
  punto, pan lateral, contrapicado, cenital, dutch, POV, pantalla partida,
  corte transversal. Máximo un plano especial por video.
- **Prohibido:** cortes duros, crash zoom, cámara en mano/shake (salvo
  shake narrativo de un choque, con timestamp), fundido a negro, repetir
  el mismo encuadre.

## 8. Subtítulos

- Blanco, negrita, contorno negro grueso (~3–4 px a 1080p), sin fondo.
- Posición: centrado horizontal, borde superior ~68% de la altura.
- Tamaño: altura de mayúscula ~3% de la altura del cuadro (~26–42 px a
  1080p).
- Chunk: 1–3 palabras (1: 66%, 2: 32%, 3: 2%), con su puntuación.
  Presentes el 100% del tiempo. Cambio **seco** entre fotogramas, sin
  animación, sin resaltado de palabra actual.
- [ANDY] estilo 1: mayúsculas, sin puntuación, pop 130%→100% en 120 ms.
  Anotar en el brief cuál de las dos reglas se usa; no mezclarlas.
- Generación: desde `words.json` (tiempos reales por palabra), agrupando
  en chunks de 1–3 palabras sin partir frases de forma que se pierda el
  sentido; el chunk cambia en el fotograma en que empieza su primera
  palabra.

## 9. Audio

- Voz: un solo narrador, ritmo ~3,64 palabras/s, sin música que se note
  en FIEL.
- SFX: grabaciones reales, con fuente y licencia anotadas; cada SFX tiene
  `t0` en el fotograma exacto del evento visible. Nunca SFX generados
  presentados como reales.
- Música: solo MEJORADO, por debajo de la voz (voz claramente dominante).
- Mezcla final: voz -16 LUFS aprox. como referencia de trabajo
  [INFERENCIA — ajustar a oído]; música al menos 12 dB por debajo de la
  voz; SFX puntuales por encima de la música, nunca por encima de la voz
  salvo el evento que la voz está describiendo en ese instante.

## 10. QA medible (ver `code/starter/scripts/check-output.py`)

- `ffprobe`: 9:16, 30 fps, duración = voz ±0,2 s.
- Cortes: diferencia máxima entre fotogramas consecutivos < 0,30 en todo
  el video (umbral usado en el análisis); ningún salto en un solo
  fotograma.
- Cámara: % de intervalos de 0,5 s con movimiento ≥ 70% (referencia 81%).
- Subtítulos: chunk máx. 3 palabras; cobertura 100% de la duración con
  voz; sincronía verificada en 3 puntos (inicio, ~50%, final).
- Personaje: en FIEL, la cara es idéntica dentro de cada plano (comparar
  3 fotogramas por plano); pies sin deslizamiento.
- Guion: palabras en rango, "You see," presente y al 62–88%.
- Archivos: todos los de §6 de SKILL.md existen y `scene-plan.json`
  valida contra su schema.
