---
name: ricks-clips-storytime-3d
description: Genera videos cortos verticales estilo Ricks Clips (@RicksClips3000) — historia real con principio lógico, personaje palito 2D viviendo en un mundo 3D real, una sola cámara virtual continua sin cortes — con código (three.js + render por fotogramas + ffmpeg), desde el guion hasta el MP4 final con voz, subtítulos palabra por palabra, SFX y música. Úsala cuando el usuario pida un video estilo Ricks Clips / Rick Clips, recrear ese estilo, un corto de lógica lateral en ese formato, o programar/generar uno de estos videos; también para analizar o clonar el estilo. No la uses para videos de plastilina, motion 2D plano, ni para el flujo híbrido Flow/Vibes de Andy (eso es otra skill).
---

# Ricks Clips Storytime 3D — super skill

Generar un corto estilo Ricks Clips **por código**, no con generador de video IA:
personajes 2D dibujados sobre un esqueleto 3D real, viviendo en un mundo 3D
construido parte por parte, iluminado por un sol real, con una cámara virtual
que vuela sin cortar, voz de un solo narrador, subtítulos de 1–3 palabras y
efectos de sonido reales en el fotograma exacto.

## 0. De dónde sale cada regla (procedencia — léelo antes de discutir nada)

Cada regla de esta skill lleva una etiqueta de procedencia. No las mezcles:
son dos cosas distintas que se parecen por fuera.

- **[RICKS-MEDIDO]** — Medido en los 20 Shorts con más vistas de
  @RicksClips3000, descargados y analizados el 2026-11-19 (283,5 M de vistas
  en total; canal con 153 Shorts) y re-analizados fotograma por fotograma el
  2026-11-25 (1.883 fotogramas, ~30.000 pares consecutivos a 30 fps).
  Fuentes: `references/01-formula-narrativa.md`,
  `references/02-analisis-visual.md`. Esto es **cómo son de verdad** los
  videos de Ricks.
- **[BOOKSHELF]** — Lo que afirma el video "How to GENUINELY make Rick Clips
  Quality Videos with only Claude (Skill Included)", canal Bookshelf,
  2026-11-23, https://www.youtube.com/watch?v=87qq6Mzz2D8 (8 min 20 s,
  500 s, 20.192 vistas al descargarlo). Transcripción completa con timestamps
  y 52 fotogramas revisados el 2026-11-25. Fuente:
  `references/03-metodo-bookshelf.md`. Esto es **cómo un imitador dice
  hacerlo con Claude + three.js**. Su skill de pago ($9 en la descripción,
  $9,99 en el capítulo — discrepancia no resuelta) **NO se compró**; nada de
  lo que solo existe dentro de esa skill de pago está verificado aquí.
- **[INFERENCIA]** — Deducción razonable a partir de lo medido o de lo
  afirmado, marcada como tal. Si una [INFERENCIA] choca con un dato
  [RICKS-MEDIDO], manda el dato.
- **[ANDY]** — Adaptación para el canal en español "A ver, genio" de Andy:
  voz, cierre y reglas de su página. Solo aplica cuando el video es para él.

### La divergencia central (no la escondas)

| Aspecto | Ricks real [RICKS-MEDIDO] | Método Bookshelf [BOOKSHELF] |
|---|---|---|
| Cortes | **0 cortes duros en 17/17** videos de la fórmula | Cámara suave sin saltos (compatible) |
| Cara | **Estática dentro de cada plano**: sin lip-sync, sin parpadeo, sin walk cycle. La expresión cambia solo al cambiar de pose. 6 estados y nada más | Cara redibujada **cada fotograma**, emociones mezcladas, transiciones de varios fotogramas, cejas primero y boca después, cambio de ojos escondido en un parpadeo + rebote de cabeza |
| Movimiento | Sin walk cycle; un brazo anima la acción; cambio de pose discreto | Esqueleto 3D completo: arrodillarse, sentarse, conducir, recoger, saltar, caer |
| Ropa | Plana, de color, fija por pose | Envuelta en forma 3D invisible, gira con el personaje, pliegues, sombras sobre la ropa |
| Mundo | Fondos 3D/cartoon ricos, estáticos en sí mismos; solo efectos (lluvia, humo, chispas) | Mundo 100% código, cada parte se mueve: puertas que se abren, guardarraíl que se dobla, sierra que gira, surcos + chispas + polvo |

**Regla de oro:** el objetivo por defecto es **FIEL** (Ricks real, medido).
El modo **MEJORADO** (Bookshelf) es un interruptor explícito del usuario:
añade cara por fotograma, esqueleto completo y mundo reactivo, y se anota en
la entrega qué se desvió del original. Nunca presentes un video MEJORADO
como "exactamente como Ricks". Si el usuario no dice el modo, pregunta una
vez y si no responde, usa FIEL.

## 1. El producto: qué es un video de este estilo

- **Formato [RICKS-MEDIDO]:** vertical 9:16, 608×1080 (12/20) o 360×640
  (8/20, re-descargas), 30 fps. Duración de la fórmula: **39–67 s, media
  57,6 s**. Guion: **145–247 palabras, media 209**, ritmo **3,64
  palabras/s** (rango 3,26–4,10). Un solo narrador, todo el video.
- **Historia:** un principio real y documentado, envuelto en una historia de
  vindicación (ver §2). Un solo principio por video.
- **Visual:** personaje palito fijo por plano + fondos ricos y coloridos +
  subtítulos palabra por palabra abajo al centro. Sin música que se note en
  Ricks [RICKS-MEDIDO]; en MEJORADO la música va por debajo de la voz
  [BOOKSHELF].
- **Montaje:** 0 cortes. Una cámara virtual continua por video (o 2–7 tramos
  unidos por whip-moves de 0,3–1,0 s). La cámara se mueve en el **80,9%**
  de los intervalos de 0,5 s; deriva media **~55 px/s a 608 px de ancho**.
  El ritmo lo dan el vuelo de cámara + los cambios de pose, no el montaje.

## 2. La fórmula narrativa (6 pasos, siempre iguales) [RICKS-MEDIDO]

En 17 de los 20 Shorts del top. Los 3 que no la siguen: #7 clip de película
(100 s), #16 chiste de cómic (11 s), #14 lista de munición (variante en
escalada, visualmente de la fórmula). Los 6 primeros del top son la fórmula.

| Paso | Cuándo | Qué pasa |
|---|---|---|
| 1. Gancho | 0–5 s, 1ª frase | Acción rara sin motivo, o paradoja. Dos moldes y nada más: "He + verbo + objeto raro y concreto" (11/17) o "If you / Imagine + situación imposible" (6/17). Nunca contexto primero. |
| 2. Humillación | 5–30 s | Autoridad o grupo se burla del protagonista que tiene razón. El espectador ya es de su equipo. La historia no es un puzzle: es una vindicación que se cocina. |
| 3. El rival hace "lo perfecto" | 30–45 s | Alguien hace lo obvio y correcto, y al principio le va mejor. La derrota del protagonista se siente real. |
| 4. La vuelta se MUESTRA | 30–45 s | 2–3 beats con números medibles que se pueden ver (en mayo cabe una moneda, en julio apenas una hoja; a los 15 min calmado, a los 20 pasea). Nada de "entonces se dio cuenta de que...". |
| 5. Revelación: "You see," | ~80% del video (media 74,5%, rango 62–88%) | En 14/17 la frase "You see," marca el momento en que la historia deja de mostrar y explica el mecanismo en 1–2 frases llanas. El mecanismo nunca se explica antes de que la historia lo demuestre. En #2 y #18 el principio ni siquiera se nombra: se entiende por la historia. |
| 6. Final en la imagen del golpe | Última frase | Termina en la frase que reencuadra todo, y se corta. Sin moraleja, sin CTA, sin "sígueme", sin pregunta al público (salvo #20). El final es el premio. |

### Detalle fino del guion [RICKS-MEDIDO]

- **Números hiperconcretos en todos:** 8 dragones, 39 pies, 82 agujeros,
  15 minutos, 300 libras, 2 millones de dólares, 19 pisos, 10.000 soldados,
  50 yardas. Lo concreto suena a verdad y se puede dibujar.
- **Diálogo directo, no resumen:** "You're wrecking my railroad!",
  "trust the oil", "attack and find out". La historia se dramatiza.
- **Saltos de tiempo que comprimen:** "Weeks later", "Then, one night",
  "The next morning", "By July", "Within a year". Una vida en 60 segundos.
- **Un solo principio real por video:** sismoscopio de Zhang Heng (132 d.C.),
  dilatación térmica, madogiwa-zoku, aceite de tormenta, hipnagogia de
  Edison, sistema de 3 tiendas del pachinko, campanas de seguridad, loop
  clothoid, rosa Baker-Miller, fijación del objetivo, ley de Benford, Hwacha,
  paradoja del teletransporte. Verificar el principio con fuente antes de
  escribir (ver §5, paso 1). No inventar datos ni atribuir citas falsas.
- **Presente y pasado mezclados, frases cortas.** Casi sin subordinadas
  largas. El narrador habla como si lo estuviera viendo pasar.

### Por qué atrapa (psicología, 5 puntos) [RICKS-MEDIDO]

1. Curiosidad sin resolver en 3 s: acción sin causa.
2. Vindicación, no puzzle: esperar a que el humillado tenga razón.
3. La humillación crea bando: cada burla es un motivo más para no irse.
4. El mecanismo llega tarde y corto: 45 s de historia, 10 s de explicación.
   La explicación es premio, no clase.
5. El final es una imagen, no una lección: se siente completo y deja
   pensando; eso premia verlo entero y compartirlo.

### Adaptación [ANDY] — solo para "A ver, genio"

- Guion en español neutro, **299 palabras, 6 párrafos**, sin pausa para
  adivinar ni etiquetas de pista (formato Van Halen / Payne / Rickover).
  Voz Fenrir para lógica lateral (Charon solo para curiosidades).
- El cierre de la página se mantiene: 1–2 frases de reflexión específica
  de la historia + invitación breve con el eslogan, **después** de la frase
  del giro. En Ricks puro no hay cierre; en Andy sí, pero corto: nada
  después del giro salvo ese cierre.
- Título para YouTube SIEMPRE (principal + 2 alternativos + forma publicada
  con 2 hashtags) y subtítulos estilo 1 SIEMPRE (ver §7).
- No presentar historias inventadas como casos reales. Toque paranormal
  solo como misterio inicial y con revelación lógica, nunca como solución.

## 3. Especificación visual — lo medido [RICKS-MEDIDO]

Todo lo de esta sección es medido, no opinado. Detalle completo con tabla
por video en `references/02-analisis-visual.md`.

### 3.1 Personaje palito

- **Sistema (17/17):** cabeza redonda blanca, extremidades negras finas,
  ropa plana de color, 1–2 accesorios que identifican el rol (sombrero,
  corona, casco, visera). El gato de #12 y el cómic de #16 son las únicas
  figuras no-palito.
- **Cara — 6 estados y nada más:** neutro (boca línea pequeña) · sonrisa
  de dientes (rectángulo con dientes) · ojos cerrados felices (∩ ∩) ·
  enfado (cejas anguladas hacia abajo) · pánico (ojos grandes + dientes
  apretados) · ojos rojos brillantes (**solo #11**). Accesorios de expresión:
  gota de sudor (#01, #18), rubor (#03 a 0:51), líneas de velocidad
  radiales (#01 en "run", único uso en el top 20).
- **Cara estática dentro de cada plano [FIEL]:** verificado a 30 fps — en
  #02 la boca es idéntica en 0,77 / 0,83 / 0,90 / 0,97 s mientras la
  narración sigue; en #05 la cara es idéntica de 0,00 a 2,00 s mientras la
  cámara hace dolly-out. **No hay lip-sync, no hay parpadeo.** La expresión
  cambia solo con el cambio de pose/plano.
- **No hay walk cycle.** Nadie camina con piernas animadas. Se desplazan
  por cambio de pose, por la cámara, o están sentados/de pie. Lo que sí se
  anima: **un brazo en acción** (serrar #02 con chispas, verter #04,
  accionar la manivela #19, apuntar #01) y cambios de pose discretos
  (sentado → de pie en #05, 3–4 s).
- **Zona del personaje vs. fondo:** la diferencia media entre fotogramas en
  la zona central es 0,140 frente a 0,089 en la franja superior del fondo
  (ratio 1,6×): el personaje se mueve más que el fondo, pero el fondo
  también se mueve (por la cámara, no por animación propia).

### 3.2 Fondos: ricos y 3D; personaje simple

- **Contraste deliberado:** fondos 3D/cartoon detallados (palacio con
  vidriera #01, estación #02, pasillo de pachinko #06, parque #09, muralla
  #19) frente a personaje de 5 trazos. La paleta dominante es oscura/terrosa
  en 12/17, con **un color de acento saturado por video**: rosa P-618
  (#10), azul mar (#04), verde oficina (#03), naranja desierto (#02/#15),
  púrpura noche (#08/#20).
- **Profundidad real:** rack focus (#03, 0:00), desenfoque de fondo en
  primer plano (#01 dragón a 0:01), perspectiva de un punto (#06),
  capas (personaje / medio / fondo).
- **Texto dentro del mundo (no es subtítulo):** periódico "THE CLICKETY
  CLACK LINE!" (#02), "PRIZE COUNTER" (#06), "P-618" (#10), "FIRE
  EMPLOYEE" (#03), "TOKYO / NEW YORK" (#20). Siempre en inglés en el
  original (en español si el video es [ANDY]), siempre parte del decorado.
- **El fondo es estático en sí mismo:** lo que se mueve en el fondo son
  efectos (lluvia #04/#11/#19, humo del tren #02, chispas #02, escombros
  #10), nunca personajes secundarios animados de forma continua.

### 3.3 Iluminación [RICKS-MEDIDO]

- **Brillo medio 0,593** (rango 0,334–0,719); **saturación media 0,438**
  (rango 0,275–0,631). El más oscuro es #05 (0,334: una bombilla en la
  oscuridad); los más brillantes #12 (0,719) y #18 (0,714).
- **Cada video pasa por 2–3 ambientes de luz** (desviación del brillo
  dentro de cada video 0,089–0,157): día → noche, interior → exterior.
  Ej.: #01 palacio cálido → atardecer → interior oscuro de la jarra;
  #04 día → tormenta nocturna; #11 día → noche lluviosa.
- **Fuentes de luz visibles y motivadas:** velas y araña (#01), bombilla
  única con cono (#05), faro del tren (#02), luna por la ventana (#08),
  sol con flare (#15), faroles (#19), neón (#06, #11). Sin luz de estudio
  plana: la luz siempre viene de algo que se ve.
- **La revelación NO tiene tratamiento de luz propio.** En 9/10
  revelaciones con "You see" el plano es un plano normal de la historia.
  Única excepción: #17 (el herrero aparece como fantasma transparente —
  efecto narrativo, porque está muerto, no regla de estilo).

### 3.4 Cámara: vuela siempre, nunca corta [RICKS-MEDIDO]

- **Cortes duros: 0 en 17/17.** Ningún par de fotogramas consecutivos a
  30 fps supera 0,30 de diferencia (máximos por video 0,105–0,299).
- **La cámara se mueve en el 80,9% de los intervalos de 0,5 s.**
- **Desplazamiento global medio: 7,25 px por 0,5 s** a 160 px de ancho
  ≈ 27 px por 0,5 s a 608 px ≈ **55 px/s**. Deriva constante.
- **Vocabulario de cámara observado (sin cortes):** push-in lento,
  dolly-out (05, 0–4 s: cara → cuerpo entero), órbita alrededor del
  personaje (02, 2–4 s), avance en perspectiva de un punto (06, 0–7 s),
  pan lateral simulado (17, 0–4 s), contrapicado (09 loop, 19 hwacha),
  cenital (12 cama, 13 fotos, 08 habitación), dutch/tilt (04 ~0:32), POV
  (11 interior del coche ~0:50), pantalla partida (20, ~0:27), corte
  transversal/diagrama (08 tumba, 01 interior de la jarra).
- **Whip-moves como transición:** 0–9 pares por video superan 0,20 de
  diferencia a 30 fps; los más rápidos #15 (9), #11 (8), #04 (6). Duran
  0,3–1,0 s y sustituyen al corte. La diferencia sube a 0,10–0,19 durante
  3–10 fotogramas seguidos y baja; nunca un salto en un solo fotograma.
- **Estructura visual por tramos:** gancho (0–5 s) abre en plano
  medio/general sobre la acción rara o en detalle de objeto, **no en
  cara**, y la cámara ya se mueve en el segundo 0; humillación (5–30 s)
  primeros planos de cara con la burla; vuelta (30–45 s) planos de
  objeto/detalle que muestran el número; revelación en plano normal;
  final en plano general o medio del golpe, corte seco al final, sin
  fundido ni tarjeta.

### 3.5 Qué NO hace nunca (17 videos de la fórmula) [RICKS-MEDIDO]

1. Cortes duros: 0. 2. Lip-sync: 0. 3. Parpadeo: 0. 4. Walk cycle: 0.
5. Cámara en mano / shake: 0 (salvo el shake narrativo de un choque en
   MEJORADO [BOOKSHELF]). 6. Zoom brusco: 0. 7. Fundido a negro o
   disolvencia larga: 0. 8. Texto en pantalla fuera de subtítulos y
   letreros del mundo: 0. 9. Subtítulo de más de 3 palabras: 0.
10. Cámara estática más de ~2 s seguidos. 11. Cambio de luz o paleta
para marcar la revelación: 0/10 (salvo #17). 12. Personaje hablando a
cámara: 0. 13. Fondo animado con vida propia: 0. 14. Plano subjetivo
prolongado: casi 0 (solo #11 POV y #08 transversal). 15. Repetición del
mismo encuadre: ningún fotograma se repite dentro de un video.

## 4. El método Bookshelf: cómo se construye por código [BOOKSHELF]

Todo lo de esta sección es lo que afirma el video 87qq6Mzz2D8, con
timestamp. Donde no se pudo verificar, se dice. El código de ejemplo de
esta skill (`code/starter/`) implementa este método en forma de esqueleto
funcional; no es el código del autor (que no se muestra completo en el
video) ni su skill de pago.

### 4.1 Stack

- **Solo Claude, en su propio PC, con three.js.** Sin generador de video
  IA, sin character sheets. (Descripción del video.)
- Mundo 100% código, parte por parte, nada descargado ni pegado. Código
  visible en pantalla a las 4:50 (ilustrativo, no verificado si es el real):
  `buildWorld(scene) { terrain(16000, 16000, wheatStrips);
  road(LEN, lanes: 2, shoulders); guardrails(dents: []);
  grass(blades: 90000); sky(clouds, sun, moon); }` +
  `new PickupBody(); new CutoffSaw(); makeSign(); makeThermos();`
- Flujo visible a las 7:28: archivos locales (`audio.mp3`, `script.txt`,
  video de referencia .mp4), orden a Claude: *"looks good, save that
  model, now lets do this vid"* — el mundo y el personaje se guardan y se
  **reutilizan entre videos**. [INFERENCIA: persistir modelo/mundo como
  asset versionado es parte del método, no un detalle.]

### 4.2 Personaje: sombreado que sigue la luz (0:55–1:32)

- Los demás: character sheets (poses pre-dibujadas) → movimiento limitado;
  cara de un solo color plano, un solo relleno sólido → se ve plano.
- Su cara: **blanco puro, cell shading en un lado, pequeño highlight en
  el borde**. El sombreado **no está fijo**: sigue la fuente de luz; si la
  luz se mueve o el personaje gira, el sombreado se mueve con él.
- Implementación exigida: el sombreado se calcula **desde la posición real
  del sol** en la escena en cada fotograma, no se pinta fijo en la cara.
  En modo FIEL el sombreado es fijo por pose (porque la cara es estática
  por plano); en modo MEJORADO se recalcula por fotograma.

### 4.3 Expresiones (1:32–2:20) — solo MEJORADO

- Dar a Claude **caras de referencia, pero sin restringirlo** a ellas.
- Cada expresión se dibuja según **lo que siente el personaje en ese
  momento exacto**. **Mezcla de emociones** (ej. ligeramente sorprendido +
  ligeramente preocupado) → expresiones que no existen en las referencias.
- Cambio de emoción: **transición en varios fotogramas, nunca salto
  brusco: las cejas se mueven primero y la boca después**; si los ojos
  deben cambiar de forma, el cambio **se esconde dentro de un parpadeo**
  y la cabeza añade **un pequeño rebote**.
- En modo FIEL esto está **prohibido**: la cara es estática por plano
  (§3.1). Si el usuario pide FIEL y luego pide "que parpadee", eso es un
  cambio de modo: anótalo.

### 4.4 Ropa y accesorios (2:20–3:25)

- La **silueta del cuerpo siempre mira a cámara**, pero la ropa se dibuja
  como envuelta en una **forma redonda invisible**; al girar el personaje,
  la ropa gira con él. **Rayas, botones, corbata y bolsillos se desplazan
  hacia el lado y se comprimen cerca del borde**, como ropa real.
- La ropa recibe **la misma luz de la escena**: un lado ligeramente más
  claro, otro más oscuro, brillo suave, highlight fino en el borde donde
  pega la luz, **líneas de pliegue** sutiles donde la tela se arrugaría.
- Las **sombras de un árbol o un techo caen también sobre la ropa**.
- **Gorros y pelo se redibujan en cada fotograma** según la inclinación
  de la cabeza: se inclinan y rotan con ella, con sus propios highlights.
- Al sostener algo (sierra, volante), el objeto **existe como objeto 3D
  real** en la escena y **las manos aterrizan sobre él y lo agarran**.
  En FIEL: el objeto es 3D y la mano llega a él en la pose; en MEJORADO
  el agarre se mantiene fotograma a fotograma.

### 4.5 Movimiento: esqueleto 3D (3:25–4:32)

- Los demás: casi siempre de pie, piernas rectas, solo las poses
  dibujadas; no pueden arrodillarse, sentarse, agacharse ni recoger cosas.
- **Esqueleto 3D subyacente: caderas, pecho, cabeza, rodillas, codos,
  manos y pies.** Se mueve por el espacio 3D como un cuerpo real.
- **Los pies quedan plantados donde pisan, sin deslizar**; rodillas y
  codos doblan como articulaciones reales; las manos llegan a los objetos
  reales con los que interactúan.
- Sobre ese esqueleto, el personaje se **redibuja en 2D, fresco, en cada
  fotograma**: cuerpo, brazos, piernas, ropa, cara y gorro se redibujan
  para la pose exacta de ese fotograma.
- Acciones demostradas: arrodillarse para cortar la carretera, sentarse
  en el coche con rodillas dobladas y manos en el volante, saltar, caer,
  blandir un martillo — manteniendo el aspecto de caricatura 2D limpia.
- En FIEL: el esqueleto existe como rig, pero el personaje solo adopta
  poses discretas por plano (sin interpolación continua de marcha). El
  rig sirve para que la pose sea anatómicamente posible y los pies no
  deslicen entre poses.

### 4.6 Mundo: construido por código, parte por parte (4:32–5:38)

- Fondos de otros: colores planos, sin textura, formas muy simples.
- Su mundo: carretera, guardarraíles, campos, coches, letreros, sierra,
  **hasta el termo de café** — todo desde código.
- Cada objeto parte por parte → **cada parte puede moverse por su
  cuenta**: puertas que se abren y revelan interior real (asientos,
  pedales, tablero, paneles gruesos), ruedas que giran, guardarraíl que
  se dobla al chocar, hoja de sierra que gira.
- **Textura en todo**: grietas y piedritas en la carretera, costuras en
  los asientos, suciedad y tornillos en el letrero; campos hasta el
  horizonte.
- **El mundo reacciona a la historia**: al cortar aparecen surcos reales
  con chispas y polvo; al chocar, el riel se dobla, el coche se abolla y
  la cámara tiembla. Cada reacción es un **evento con timestamp** en el
  plan de escenas (§5, paso 4), no un adorno: si la voz dice "surco", el
  surco existe en el mundo desde ese fotograma y permanece después.

### 4.7 Iluminación: un sol real (5:38–6:32) [BOOKSHELF]

- Luz plana en los demás: todo igual de brillante, casi sin sombras.
- **Sol real en el cielo**; todo recibe su luz. Objetos con **sombras
  reales en el suelo**; **nubes con sombras suaves que se desplazan por
  los campos**.
- Objetos brillantes (coches, sierra, casco) atrapan la luz con pequeños
  highlights.
- **Ciclo de hora del día**: día → atardecer → noche oscura, donde los
  faros iluminan la carretera y todo lo demás queda oscuro.
- Los personajes reciben **ese mismo sol**: sombreado y highlights siguen
  la luz, así que siempre parecen pertenecer a la escena; **incluso de
  noche las caras se mantienen blancas y limpias, no gris fangoso**; y si
  algo proyecta una sombra sobre un personaje (árbol, techo), esa sombra
  también cae sobre él.
- Regla de implementación: **una sola fuente de luz principal** (el sol,
  con posición/ángulo/hora) + luces puntuales justificadas (faro, bombilla,
  luna, neón). Nunca luz de relleno plana sin fuente visible. La cara
  blanca nunca se oscurece a gris por la noche: se mantiene blanca y se
  sombrea solo en un lado.

### 4.8 Cámara y sonido (6:32–7:27) [BOOKSHELF]

- **La cámara siempre sigue la historia**: cuando la voz menciona un
  objeto o una acción, la cámara hace **zoom suave** hacia eso (la sierra
  cortando, el café derramándose) y luego **vuelve con ease**; todos los
  movimientos son **lentos y suaves, sin saltos bruscos**.
- **Ángulos creativos**: a ras de carretera junto a los surcos, alto
  mirando la autopista, a través de la ventana lateral del coche, y desde
  el **POV del conductor**.
- **SFX = grabaciones reales en el momento exacto**: la sierra al cortar,
  coches pasando, el crujido al chocar con el riel, el chapoteo del café.
  *"None of these sounds are generated by Claude. It downloads them
  straight from the internet"* — es decir, SFX descargados de internet.
  **Fuente exacta no verificada** en el video (no nombra ningún sitio):
  usa una biblioteca libre con licencia clara (p. ej. freesound.org /
  OpenGameArt) y anota la fuente de cada SFX en el plan. Nunca generes
  SFX con IA y los presentes como grabaciones reales.
- La música de fondo queda **por debajo de la voz**: ambienta sin tapar.
  En el video del autor la música es "Gone with the wind" by gchoc
  (OpenGameArt). En Ricks puro [RICKS-MEDIDO] no hay música que se note:
  si el modo es FIEL, música ausente o a nivel casi inaudible; si es
  MEJORADO, música por debajo de la voz con la mezcla medida en §7.

### 4.9 Planificación (7:27–7:43) [BOOKSHELF]

- Planificar **cada escena con todo detalle antes de que se haga nada**:
  movimientos de cámara, ángulos, qué hace cada personaje y qué pasa en
  cada línea de la voz. *"AI is only as smart as the person prompting
  it."*
- El prompt de planificación visible en el video es **un solo mensaje
  largo en prosa, escena por escena**, que describe acción, posición de
  cámara, zooms, transiciones por fundido, time-lapse a la noche, sacudida
  de cámara en el choque, y referencias a otros videos. En esta skill ese
  plan se formaliza como `scene-plan.json` (§5, paso 4): la prosa es la
  entrada, el JSON es el contrato que ejecuta el render. Nunca renders
  sin plan aprobado.

## 5. Flujo de trabajo (10 pasos, en orden, sin saltarse ninguno)

### Paso 0 — Brief (1 mensaje)
Pide y fija por escrito antes de empezar: tema/principio, idioma (EN
original / ES [ANDY]), modo FIEL o MEJORADO, duración objetivo (39–67 s
Ricks; 95–115 s si es [ANDY] con voz Fenrir), voz (narrador único), y qué
se entrega (MP4 + subtítulos + título + caption). Si falta el modo, usa
FIEL. Guarda el brief en `project/brief.md`.

### Paso 1 — Investiga y verifica el principio
Un solo principio real y documentado por video. Busca la fuente, anota
qué está verificado y qué es dudoso, y qué NO se debe afirmar. Ejemplos
de matices que ya costaron una historia: Lamarr no inventó el Wi-Fi;
el método canario de Musk está en disputa y no hubo burla pública.
Si el principio no se sostiene, dilo y cambia de historia: no escribas
el guion. Guarda en `project/research.md` con fuentes.

### Paso 2 — Guion (fórmula §2)
Escribe el guion con los 6 pasos. Controles: 145–247 palabras (EN) o 299
palabras / 6 párrafos (ES [ANDY]); gancho en la 1ª frase; humillación
con burla textual; rival que hace lo perfecto; vuelta con 2–3 medidas
concretas; "You see," / "Verás," al ~75%; final en la frase del giro.
Frases cortas, diálogo directo, números hiperconcretos, saltos de tiempo.
Sin moraleja ni CTA (salvo cierre [ANDY]). Plantilla:
`templates/guion-template.md`.

### Paso 3 — Voz y tiempos por palabra
Genera la voz del narrador (un solo narrador, ritmo constante ~3,64
palabras/s). Transcribe la voz real con timestamps por palabra y verifica
palabra por palabra contra el guion: si la voz se desvía, se corrige la
voz, nunca el guion en silencio. La duración de cada escena sale de la
voz, nunca de planos fijos. Guarda `voice.wav`, `words.json`,
`sentences.json`. Si la voz es del usuario, no la regeneres sin que lo
pida.

### Paso 4 — Plan de escenas (el contrato)
Antes de generar nada, escribe `scene-plan.json` (esquema en
`templates/scene-plan.schema.json`, ejemplo en
`examples/arbol-instinto/scene-plan.json`): una entrada por frase de la
voz, con: `t0/t1` desde `words.json`; acción del personaje (pose del rig,
no descripción vaga); emoción (uno de los 6 estados en FIEL; mezcla en
MEJORADO); cámara (tipo, inicio/fin, duración, objetivo — el objeto que
la voz menciona); mundo (qué objetos, qué reacción/evento con timestamp);
luz (hora del día, fuente); SFX (archivo, fotograma exacto); subtítulo
(chunk de 1–3 palabras). Regla: **si la voz nombra algo, eso está en
pantalla en ese segundo; si el plan pide una acción que la voz no dice,
se corrige el plan, no la voz.**

### Paso 5 — Mundo y personajes (three.js)
Construye el mundo parte por parte desde código (`code/starter/src/world.js`
como punto de partida): terreno, carretera/calle, edificios, objetos con
partes móviles, cielo con sol/luna/nubes. Cada objeto es una función/clase
con sus partes; nada descargado ni pegado salvo texturas procedurales.
Personaje: rig 3D (caderas, pecho, cabeza, rodillas, codos, manos, pies)
+ dibujo 2D encima por fotograma (MEJORADO) o por pose (FIEL). Ropa
envuelta en forma invisible, con pliegues y highlights; sombras que caen
sobre la ropa. Guarda el modelo/mundo reutilizable ("save that model")
antes del siguiente video.

### Paso 6 — Render por fotogramas
Renderiza a 30 fps, 608×1080 (o 720×1280 si el usuario lo pide; nunca
cambies la resolución a mitad de proyecto). Cada fotograma: sol → sombras
→ personaje (pose/emoción de ese fotograma) → mundo (eventos activos) →
cámara (posición de ese fotograma). Sin atajos: si un fotograma sale con
la mano deformada o el objeto fuera de sitio, se corrige el rig/plan, no
se esconde con un corte (no hay cortes).

### Paso 7 — Cámara, subtítulos, SFX y música
- **Cámara:** una sola trayectoria continua por video; whip-moves de
  0,3–1,0 s como única transición; zoom suave al objeto que la voz
  menciona y ease de vuelta; sin saltos bruscos. Un plano especial por
  video como mucho (POV, cenital, contrapicado, dutch, pantalla partida,
  corte transversal).
- **Subtítulos:** blanco, negrita, contorno negro grueso, abajo al centro,
  borde superior ~68% de la altura, altura de mayúscula ~3% del cuadro,
  **1–3 palabras por chunk (66% / 32% / 2%)**, cambio **seco sin animación**
  (sin pop, sin fundido), presentes el 100% del tiempo, con la puntuación
  del chunk. En [ANDY] se usa el estilo 1 (mayúsculas, sin puntuación,
  pop 130%→100% en 120 ms — esa es la excepción documentada de Andy, no
  la regla de Ricks; anota cuál usas). Sin karaoke: todo el chunk en
  blanco. Nunca más de 3 palabras.
- **SFX:** grabaciones reales, cada una en el fotograma exacto del evento
  (sierra al cortar, crujido al chocar, chapoteo). Anota fuente y licencia.
- **Música:** solo MEJORADO, por debajo de la voz (voz claramente por
  encima; en el video del autor la mezcla se muestra como voz casi llena
  y música baja). En FIEL, sin música.

### Paso 8 — Ensamblaje
Une fotogramas + voz + SFX + música con ffmpeg en un solo MP4 vertical.
La voz es la única pista narrativa; el audio de los clips no existe
(los renders no llevan audio propio). Duración final = duración de la
voz (±0,2 s). Sin fundido final, sin tarjeta, sin CTA quemado.

### Paso 9 — Verificación (puertas, no sugerencias)
Corre `code/starter/scripts/check-output.py` y la lista de control del
§8. Si una puerta falla, se corrige y se vuelve a verificar: no se
entrega un video con una puerta fallida "avisando" salvo que el usuario
lo ordene explícitamente ("armar así como está"), y en ese caso se deja
constancia escrita de lo aceptado.

## 6. Archivos que entrega cada proyecto

```
project/
  brief.md            # paso 0
  research.md         # paso 1, con fuentes
  guion.txt           # paso 2, texto limpio listo para voz
  voice.wav + words.json + sentences.json   # paso 3
  scene-plan.json     # paso 4, el contrato
  world/              # paso 5, código del mundo + modelo guardado
  frames/             # paso 6 (o render directo a video)
  video_FINAL.mp4     # paso 8
  video_FINAL_SUBTITULOS.mp4  # paso 7, si aplica
  titulo-youtube.txt  # principal + 2 alternativos + forma publicada
  caption.txt         # si es [ANDY]
  QA.md               # paso 9, resultado de cada puerta
```

## 7. Números de referencia rápida (para no tener que buscarlos)

| Medida | Valor |
|---|---|
| Duración fórmula | 39–67 s, media 57,6 s |
| Palabras (EN) | 145–247, media 209 |
| Ritmo narración | 3,64 palabras/s (3,26–4,10) |
| "You see," | 14/17; posición media 74,5% (62–88%) |
| Cortes duros | 0 en 17/17 |
| Cámara en movimiento | 80,9% del tiempo; deriva ~55 px/s a 608 px |
| Whip-move | 0,3–1,0 s; 0–9 por video |
| Brillo / saturación medios | 0,593 / 0,438 |
| Ambientes de luz por video | 2–3 |
| Subtítulo: palabras/chunk | 1 (66%), 2 (32%), 3 (2%); máx. 3 |
| Subtítulo: posición | borde superior ~68% altura; altura ~3% |
| Expresiones (FIEL) | 6 estados, estática por plano |
| Top 20 total | 283,5 M vistas; top 35,1 M ("The Ancient Jar That Warned an Empire") |
| Video Bookshelf | 500 s; capítulos en §4; skill de pago no verificada |

## 8. Lista de control antes de entregar

- [ ] Guion: gancho en 1ª frase, humillación con burla, rival "perfecto",
  vuelta con medidas, "You see," al ~75%, final en el giro, sin moraleja
  ni CTA (salvo cierre [ANDY])
- [ ] Principio real verificado con fuente; nada inventado presentado
  como real
- [ ] Palabras y duración en rango; ritmo ~3,64 palabras/s
- [ ] Voz verificada palabra por palabra; tiempos de escena desde la voz
- [ ] Plan de escenas aprobado antes de renderizar; cada cosa que la voz
  nombra está en pantalla en ese segundo
- [ ] 0 cortes duros (medido, no "parece que no hay")
- [ ] Cámara en movimiento ~81% del tiempo; sin cámara estática >2 s
- [ ] Personaje: FIEL = cara estática por plano, sin lip-sync/parpadeo/
  walk cycle; MEJORADO = transiciones con cejas primero, ojos en parpadeo
- [ ] Pies plantados, sin deslizar; manos llegan a los objetos reales
- [ ] Sombreado sigue la luz (o fijo por pose en FIEL, anotado); cara
  blanca de noche, nunca gris fangoso
- [ ] Luz motivada y visible; 2–3 ambientes; revelación sin cambio de luz
  (salvo efecto narrativo justificado)
- [ ] Subtítulos 1–3 palabras, cambio seco, 100% del tiempo, posición 68%
- [ ] SFX reales en el fotograma exacto, con fuente; música por debajo de
  la voz (o ausente en FIEL)
- [ ] Sin texto fuera de subtítulos/letreros del mundo; sin tarjeta final
- [ ] MP4 vertical 9:16, 30 fps, duración = voz ±0,2 s; título YouTube
  entregado (siempre en [ANDY])
- [ ] QA.md con cada puerta y su resultado; defectos aceptados por el
  usuario, por escrito

## 9. Errores que ya se cometieron (para no repetirlos)

- Presentar un video MEJORADO como "exactamente Ricks": la cara por
  fotograma y el parpadeo **no existen** en Ricks real.
- Poner la pausa al final de la escena anterior en vez de al inicio de
  la siguiente (la línea de tiempo sale de la voz, con sus pausas).
- Nombrar en el prompt a un personaje que debe quedarse quieto u oculto:
  "One character: X" ordena mostrarlo y animarlo (lección del caracol).
- Regenerar con IA una historia completa sin que lo pidan; el método aquí
  es código, no regeneración.
- Dar por bueno un video porque "se ve bien": medir cortes, subtítulos,
  duración y sincronía con números (§8 y `check-output.py`).
- Comprar o prometer la skill de pago de Bookshelf: no se compró, no se
  verifica, no se promete su contenido.
- Afirmar herramientas/flujo de producción de Ricks: el canal no ha
  publicado cómo produce; "láminas IA + marionetas" era inferencia, no
  hecho. Esta skill reconstruye el estilo, no revela el flujo real del
  canal.

## 10. Referencias y código

- `references/01-formula-narrativa.md` — análisis top 20 (2026-11-19).
- `references/02-analisis-visual.md` — análisis fotograma por fotograma
  (2026-11-25), tabla por video y ejemplos con timestamp.
- `references/03-metodo-bookshelf.md` — video 87qq6Mzz2D8, capítulo por
  capítulo, con citas y lo no verificado.
- `references/04-especificacion-tecnica.md` — contratos técnicos
  (rig, cara, cámara, luz, subtítulos, SFX, render).
- `templates/` — guion, scene-plan (schema + ejemplo), brief.
- `code/starter/` — esqueleto three.js + render + QA. Léelo antes de
  escribir código nuevo: es el punto de partida, no un adorno.
- `examples/arbol-instinto/` — ejemplo completo trabajado (el corto del
  árbol junto a la carretera, del video de Bookshelf + #11 de Ricks).
