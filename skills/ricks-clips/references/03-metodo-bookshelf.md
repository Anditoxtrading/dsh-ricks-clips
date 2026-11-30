# INFORME — Video 87qq6Mzz2D8

## "How to GENUINELY make Rick Clips Quality Videos with only Claude (Skill Included)"

**Fuente:** https://www.youtube.com/watch?v=87qq6Mzz2D8
**Fecha de descarga y análisis:** 2026-11-25 (~13:02–13:30 AST)
**La skill de pago ($9 / $9.99 en Skool) NO se compró ni se intentó comprar.** Solo se analizó el video público.

---

## 1. Ficha técnica del video

| Dato | Valor |
|---|---|
| Título | How to GENUINELY make Rick Clips Quality Videos with only Claude (Skill Included) |
| Canal | Bookshelf (`UCjkunRM8SPS7MXzr2QMASmw`) |
| Fecha de publicación | 2026-11-23 |
| Duración | 500 s (500,11 s según ffprobe) |
| Resolución / fps | 640×360, 30 fps, H.264 + AAC |
| Tamaño descargado | 17,28 MiB (formato 18 de yt-dlp, progresivo) |
| Vistas al descargar | 20.192 |
| Likes / comentarios al descargar | 552 / 166 |
| Música del video | "Gone with the wind" by gchoc (OpenGameArt) |
| Hashtags | #ClaudeAI #AIAnimation #threejs |
| Enlace de la skill | https://www.skool.com/bookshelf-knowledge-7329/about (comunidad "Bookshelf Knowledge" en Skool) |

### Descripción oficial completa (verbatim, desde los metadatos de YouTube)

> How to make Rick Clips quality animated videos with only Claude, step by step. 2D characters living in a real 3D world, every object built from code, lit by a real sun, with smooth cameras and real sound effects. Made on my own PC with three.js. No AI video generator, no character sheets.
>
> In this video:
> • Why most AI cartoons look flat (character sheets, one-colour faces, flat lighting)
> • Shading that follows the light, so the characters never look flat
> • Faces drawn from emotions every frame, with blended feelings and blinks
> • Clothes wrapped round an invisible 3D body, so they turn with the character
> • A real 3D skeleton under every character: kneel, sit, drive, pick things up
> • A whole world built from code, part by part: opening car doors, bending guardrails, a spinning saw
> • A real sun, cloud shadows, sunsets and dark nights with headlights
> • Cameras that follow the story, and real sound effects on the exact frame
> • How I plan every scene before anything gets made
>
> Get the skill, the prompt guide, the camera editor and the music picker ($9): https://www.skool.com/bookshelf-knowledge-7329/about

**Discrepancia de precio no resuelta:** la descripción dice `($9)`, pero el título del capítulo 7:43 dice "The skill ($9.99)" y el distintivo en pantalla durante ese capítulo dice `sk $9.99`. No se verificó cuál es el precio real en Skool (no se visitó el checkout).

### Capítulos oficiales (desde los metadatos de YouTube)

| Inicio | Título |
|---|---|
| 0:00 | Rick Clips quality |
| 0:19 | My video vs his |
| 0:52 | The real difference |
| 0:55 | Characters and shading |
| 1:32 | Expressions |
| 2:20 | Clothes and accessories |
| 3:25 | Character movement |
| 4:32 | Backgrounds and objects |
| 5:38 | Lighting |
| 6:32 | Camera and sound effects |
| 7:27 | Planning every scene |
| 7:43 | The skill ($9.99) |
| 8:16 | Outro |

---

## 2. Método de este análisis y limitaciones

- **Descarga:** yt-dlp 2026.10.26 con `player_client=android`, formato 18. El primer intento falló con `SSL: CERTIFICATE_VERIFY_FAILED` (CA del proxy de salida no confiado por el bundle de certifi del venv); se resolvió añadiendo `/run/hatch/egress-tls/ca-bundle.pem` al `cacert.pem` de certifi del venv `~/.streamclips/venv` (arreglo ya documentado en `~/AGENTS.md`).
- **Transcripción:** faster-whisper **small** (int8, CPU), inglés, con timestamps por palabra. 189 segmentos, 1.560 palabras. Archivo: `transcript_small.txt` (en esta misma carpeta). Se intentó primero el modelo **medium**, pero a los ~12 min seguía sin terminar en esta CPU compartida y se cambió a small (la tarea permitía small o medium).
- **Fotogramas:** 52 fotogramas extraídos con ffmpeg (2–5 por capítulo) y revisados visualmente uno por uno. Carpeta: `frames/`. El video es 640×360; los clips del corto se muestran en vertical 9:16 centrados sobre fondo oscuro.
- **Subtítulos de YouTube:** se intentó descargar los auto-subtítulos en inglés como contraste, pero YouTube devolvió **HTTP 429 Too Many Requests**. No se pudo contrastar la transcripción con ellos.
- **Notas de fiabilidad del ASR (modelo small):** hay al menos dos palabras dudosas, marcadas donde aparecen:
  - `[218.18]` el ASR dice *"meal"* en *"so it can't convincingly meal, sit, crouch, or pick something up"* — por contexto es casi seguro **"kneel"** (el video entero habla de arrodillarse; el fotograma 3:40 muestra "kneel ✗"). Se cita como lo oyó el ASR y se anota la corrección probable.
  - `[30.68]` el ASR dice *"You clicked a tree beside an empty road"* — por contexto (sierra, cortar) lo probable es **"cut"**, pero no se puede confirmar al 100% solo con este audio; se marca como dudoso.
- **No verificado:** todo lo que el autor afirma sobre su skill de pago (contenido exacto, prompts, editor de cámara en funcionamiento) NO se pudo comprobar porque no se compró. Tampoco se ve en el video el código completo, el proceso de render, la resolución/fps del render final, ni cuánto tarda en generarse un video. Eso se marca como "no verificado" donde corresponde.

---

## 3. Resumen ejecutivo — la tesis del autor en 7 ideas

1. **Los demás usan *character sheets*** (poses pre-dibujadas): movimiento limitado, cara de un solo color plano, ropa que siempre mira a cámara o salta de ángulo.
2. **Él no usa character sheets ni generador de video IA.** Todo lo hace **solo con Claude, en su propio PC, con three.js**.
3. **Personajes 2D dibujados de nuevo en cada fotograma**, pero guiados por un **esqueleto 3D real** (caderas, pecho, cabeza, rodillas, codos, manos, pies) y por una **forma corporal 3D invisible** sobre la que se envuelve la ropa.
4. **Sombreado que sigue la luz** (cell shading en un lado + highlight en el borde), calculado desde la posición real del sol en la escena; de noche las caras siguen blancas y limpias.
5. **Caras dibujadas desde la emoción del momento**, con emociones mezcladas, transiciones de varios fotogramas, cejas primero y boca después, cambios de ojos escondidos dentro de un parpadeo y un pequeño rebote de cabeza.
6. **Mundo 100% 3D construido por código, parte por parte** (nada descargado ni pegado): carretera, guardarraíles, campos, coches, letreros, sierra, termo; cada parte se mueve por su cuenta y el mundo reacciona a la historia (surcos, chispas, polvo, riel doblado, coche abollado, cámara que tiembla).
7. **Cámara que sigue la historia** (zoom suave a lo que menciona la voz, sin saltos) + **SFX de grabaciones reales descargadas de internet**, colocadas en el fotograma exacto, y música de fondo por debajo de la voz. Todo se planifica escena por escena **antes** de generar nada: *"AI is only as smart as the person prompting it."*

---

## 4. Capítulo por capítulo: qué dice y qué se ve

### 0:00–0:19 — Rick Clips quality

**Lo que dice** (0:00–0:19):
> "If you clicked on this video, you probably know who Rick Clips is. His AI videos get at least a million views every day. And in this video, I'll show you how to make videos that come genuinely close to his quality. Before you write me off as another YouTube guru who promises Rick-level videos and delivers nothing close, let me show you the results. Here's a video I made myself."

**Lo que se ve:**
- 0:02 — Captura del canal de YouTube **Ricks Clips** (`@RicksClips3000`): banner rojo con "RICKS CLIPS" en blanco, avatar "R", **358k subscribers, 154 videos**, bio *"Hey I'm Rick! Just a regular guy who loves doing voiceovers…"*. Texto en pantalla: *"Do you know who Rick Clips is?"*.
- Subtítulos quemados en todo el video: letra blanca con borde negro, **la palabra clave de cada frase en amarillo** (ej. "know", "come", "genuinely").
- 0:10 — Diapositiva azul oscuro con icono de birrete en círculo azul: **"HOW TO MAKE VIDEOS"**.
- 0:17 — Tarjeta "YouTube Guru / $$$ course" con bocadillo *"Make Rick-level videos in 5 minutes!"* y sello rojo estampado **"NOTHING CLOSE"**.

### 0:19–0:52 — My video vs his

**Lo que dice** (0:19–0:51): muestra su video, luego la comparación lado a lado, y dentro del corto se oye la voz del propio corto:
> "And here's a side-by-side comparison. You [clicked/cut — ASR dudoso] a tree beside an empty road, cars will steer right into it! You see, the road runs dead straight for miles, and the only thing beside it is this one tree. But somehow, somebody hits it every—" *(la frase queda cortada a propósito)*
> "I'll walk you through how I achieve this quality, and how you can make these videos yourself. I've also built tools into the skill that let you shape the video exactly the way you want it. So, stay until the end."

**Lo que se ve:**
- 0:22 — **"MADE BY ME"** en amarillo, con 3 clips verticales del corto: (1) personaje stickman de cara redonda blanca, bigote, gorra roja/blanca y camisa verde a cuadros, de pie junto a una **bomba negra con mecha**; (2) el mismo personaje con una **sierra circular naranja** cortando; (3) **POV del conductor de noche**: luna llena, carretera oscura, volante y tablero iluminados.
- 0:30 — Fundido a oscuro (transición).
- 0:40 — Comparación lado a lado: izquierda **"OTHERS"** (píldora roja), derecha **"MINE"** (píldora verde), **"VS"** amarillo en el centro. Ambos muestran el mismo árbol junto a la carretera con un letrero "7" (rojo en OTHERS, negro en MINE). La versión MINE se ve más rica en luz, hierba y detalle; la de OTHERS más plana.
- 0:48 — Diapositiva **"TOOLS INCLUDED IN THE SKILL"**: dos miniaturas borrosas con iconos (cámara azul, música morada) y **"???"** debajo de cada una — adelanto de las dos herramientas, sin revelarlas aún.

### 0:52–0:55 — The real difference

**Lo que dice** (0:52–0:55): *"So, what's the real difference between my videos and everyone else's? Let's start with the characters."* Capítulo de transición de solo 3 segundos; en pantalla solo fondo oscuro con los subtítulos.

### 0:55–1:32 — Characters and shading

**Lo que dice** (0:57–1:32):
> "Most creators rely on character sheets, which are sets of pre-drawn poses of the character. Because of that, every movement is limited. And I'll show you exactly what that means shortly. Their characters are also usually a single flat color. The entire face is one solid fill, which is what makes it look flat. Now, look at mine. The face is pure white, with cell shading on one side and a small highlight along the edge. That shading isn't fixed in one spot. It follows the light source in the scene. So, if the light moves or the character turns, the shading moves with it. That's what keeps the character from looking flat."

**Lo que se ve:**
- Etiqueta superior izquierda **"1 CHARACTERS"** (píldora amarilla).
- 1:05 — Tarjeta de *character sheet*: personaje con chaleco azul, texto **"WALK A / POSE 4 / 10"**, y a la derecha un candado rojo con **"LIMITED / only the drawn poses"**.
- 1:15 — **"FLAT CHARACTERS"**: clip "OTHERS" de un personaje con bandana y camisa roja, con líneas amarillas que señalan la cara y rótulos: *"one flat colour"*, *"one solid fill"*, *"no shading, no highlight"*.
- 1:25 — **"LIGHT-FOLLOWING SHADING"**: cara blanca grande con **sombra celeste/grisácea en la parte inferior** y un sol amarillo dibujado arriba; rótulo *"follows the light source"*.

**Detalle técnico clave:** la cara es **blanco puro** con cell shading en un lado y un pequeño highlight en el borde; el sombreado **no está fijo**: sigue la fuente de luz, así que si la luz se mueve o el personaje gira, el sombreado se mueve con él.

### 1:32–2:20 — Expressions

**Lo que dice** (1:34–2:19):
> "Others use a fixed set of faces. One for happy, one for sad, one for angry, and that's it. This gives the character limited expressions, and it shows. My approach is different. I give Claude reference faces to work from, but it isn't restricted to them. Claude draws every expression based on what the character is feeling in that exact moment. It can even blend emotions, like slightly surprised and slightly worried at the same time, which produces expressions that don't exist in the references at all. When the emotion changes, the face doesn't snap from one expression to the next. It transitions across several frames. The eyebrows move first and the mouth follows. If the eyes need to change shape, the switch is hidden inside a blink, and the head adds a small bounce so the change feels natural."

**Lo que se ve:**
- Etiqueta **"2 EXPRESSIONS"** y rótulo rojo **"OLD EXPRESSION SET"**.
- 1:45 — **"MY EXPRESSIONS"** (diapositiva de transición).
- 1:55 — **"BLENDED EMOTIONS"** (diapositiva de transición).
- 2:05 — **"CHANGING FACES"**: dos tarjetas, **Neutral** (cara seria, fondo azul) → flecha → **Surprised** (ojos muy abiertos, boca pequeña, fondo verde).
- 2:15 — **"HIDDEN IN A BLINK"**: 11 mini-caras en fila mostrando la secuencia de un parpadeo, con el texto *"dot eyes → lidded eyes"* (ojos de punto → ojos con párpado).

**Detalles técnicos clave:**
- Se le dan a Claude **caras de referencia, pero sin restringirlo** a ellas.
- **Mezcla de emociones** (ej. ligeramente sorprendido + ligeramente preocupado a la vez) que produce expresiones que no existen en las referencias.
- **Transición en varios fotogramas**, nunca salto brusco: **las cejas se mueven primero y la boca después**; si los ojos deben cambiar de forma, el cambio **se esconde dentro de un parpadeo** y la cabeza añade **un pequeño rebote** para que se sienta natural.

### 2:20–3:25 — Clothes and accessories

**Lo que dice** (2:22–3:24):
> "In most videos, the clothing either always faces the camera or flips abruptly from one angle to another when the character turns. Here's how I handle it. The body shape always faces the camera, but the clothing is drawn as if it's wrapped around a round invisible form underneath. When the character turns, the clothes turn with them. The stripes, buttons, tie, and pockets shift toward the side and compress near the edge, just like real clothing on a real body. The clothing is also lit by the same light as the rest of the scene. One side is slightly brighter and the other slightly darker, with a soft sheen, a thin highlight along the edge where the light hits, and subtle fold lines where the fabric would bunch up. If something casts a shadow on the character, like a tree or a roof, that shadow falls across the clothing too. Accessories follow the same logic. Hats and hair are redrawn every frame to match the tilt of the head, so they lean and rotate with it, and they get their own highlights. When a character holds something, like a saw or a steering wheel, that object exists as a real 3D object in the scene, and the hands land on it and grip it."

**Lo que se ve:**
- 2:25 — **"OTHERS: CLOTHES"**, rótulo rojo *"always facing the camera"*: clip de un personaje con casco y capa roja frente a un muro de piedra, siempre de frente.
- 2:35 — **"AN INVISIBLE ROUND FORM"**: el personaje de la gorra roja/blanca y camisa verde a cuadros; rótulo lateral *"1 — clothes are wrapped around…"*.
- 2:50 — **"LIT BY THE SCENE"** con icono de sol amarillo; rótulo *"2 — the same light as the scene"*. Se ve el brillo lateral de la camisa a cuadros.
- 3:05 — **"SHADOWS FALL ON THE CLOTHES"**, etiqueta *"slowed down"* (el clip va a cámara lenta): el personaje camina y una sombra cruza su ropa; rótulos *"a tree or a roof casts a shadow… / …and it lands on the clothes"*.
- 3:20 — **"HOLDING REAL 3D OBJECTS"**: interior del coche de noche, volante y tablero con detalle; rótulos *"a saw"*, *"a steering wheel"*.

**Detalles técnicos clave:**
- La **silueta del cuerpo siempre mira a cámara**, pero la ropa se dibuja como envuelta en una **forma redonda invisible**; al girar el personaje, la ropa gira con él.
- **Rayas, botones, corbata y bolsillos se desplazan hacia el lado y se comprimen cerca del borde**, como ropa real sobre un cuerpo real.
- La ropa recibe **la misma luz de la escena**: un lado ligeramente más claro, el otro más oscuro, brillo suave, highlight fino en el borde donde pega la luz y **líneas de pliegue** sutiles donde la tela se arrugaría.
- Las **sombras de un árbol o un techo caen también sobre la ropa**.
- **Gorros y pelo se redibujan en cada fotograma** según la inclinación de la cabeza: se inclinan y rotan con ella, con sus propios highlights.
- Al sostener algo (sierra, volante), el objeto **existe como objeto 3D real** en la escena y **las manos aterrizan sobre él y lo agarran**.

### 3:25–4:32 — Character movement

**Lo que dice** (3:27–4:32):
> "Others use character sheets for movement as well, and that creates the same limitations. The character is almost always standing, the legs stay straight, and the only poses available are the ones that were drawn, so it can't convincingly kneel, sit, crouch, or pick something up. My approach is built around how the arms, legs, and body are animated. Every character has an underlying 3D skeleton, with hips, chest, head, knees, elbows, hands, and feet. That skeleton moves through 3D space like a real body. The feet stay planted where they step, so there's no sliding. The knees and elbows bend the way real joints do, and the hands reach the actual objects they're interacting with. On top of that skeleton, the character is drawn in 2D, fresh, on every single frame. The body, arms, legs, clothing, face, and hat are all redrawn to match the pose for that exact frame. That means the character can do almost anything. Kneel down to cut the road, sit in a car with bent knees and hands on the wheel, jump, fall, or swing a hammer, all while still looking like a clean 2D cartoon."

*(Nota ASR: en el segmento [217.98–221.92] el modelo escribió "meal" donde el contexto exige "kneel"; la cita de arriba usa "kneel" con esa salvedad.)*

**Lo que se ve:**
- 3:30 — **"OTHERS: MOVEMENT"** + tarjeta **"CHARACTER SHEET · MOVEMENT"** con 10 poses: IDLE, WAVE, POINT, WALK A, WALK B, SHRUG, HANDS UP, THINK, TALK, SAD. Subtítulo: *"every pose is a pre-drawn frame: pick one, swap to the next"*.
- 3:40 — **"WHAT SHEETS CAN'T DO"**: dos tarjetas con ✗ roja: **kneel** (icono de pies) y **sit** (icono de silla).
- 3:55 — **"IT MOVES IN 3D"**: **esqueleto luminoso azul/blanco** (círculo = cabeza, puntos = articulaciones, líneas = huesos) **girando en el espacio 3D**; texto *"rotating in 3D space"*.
- 4:10 — **"DRAWN IN 2D, EVERY FRAME"**: el personaje de la gorra cortando con la sierra.
- 4:25 — **"SIT WITH BENT KNEES, HANDS ON THE WHEEL"** en amarillo grande: el personaje sentado dentro de una camioneta blanca, con gafas, manos en el volante.

**Detalles técnicos clave:**
- **Esqueleto 3D subyacente** con caderas, pecho, cabeza, rodillas, codos, manos y pies; se mueve por el espacio 3D como un cuerpo real.
- **Los pies quedan plantados donde pisan, sin deslizar**; rodillas y codos doblan como articulaciones reales; las manos llegan a los objetos reales con los que interactúan.
- Sobre ese esqueleto, el personaje se **redibuja en 2D, fresco, en cada fotograma**: cuerpo, brazos, piernas, ropa, cara y gorro se redibujan para la pose exacta de ese fotograma.
- Acciones posibles que muestra: arrodillarse para cortar la carretera, sentarse en el coche con rodillas dobladas y manos en el volante, saltar, caer, blandir un martillo — manteniendo el aspecto de caricatura 2D limpia.

### 4:32–5:38 — Backgrounds and objects

**Lo que dice** (4:34–5:37):
> "Other creators use 3D backgrounds too, but they're mostly flat colors with no texture and very simple shapes. In my videos, the whole world is real 3D, and Claude builds every single thing in it from code. Nothing is downloaded or pasted in. The road, the guardrails, the fields, the cars, the signs, the saw, even the coffee thermos. All of it is built from scratch. Because Claude builds each object part by part, every part can move on its own. Car doors open to reveal a real interior, with seats, pedals, a dashboard, and thick door panels. The wheels turn. A guardrail bends when a car hits it. The saw's blade spins. Everything has texture too. The road has cracks and small stones. The seats have stitching. The sign has dirt and bolts on it. And the fields stretch all the way to the horizon. The world also reacts to the story. When he cuts the road, real grooves appear, along with sparks and dust. When a car crashes, the rail bends. The car gets dented and the camera shakes."

**Lo que se ve:**
- 4:35 — Diapositiva **"PART 5 / BACKGROUNDS & OBJECTS"** con icono de capas amarillo.
- 4:50 — **"MY WORLD: REAL 3D"**: a la derecha, código en pantalla (transcrito íntegro abajo); a la izquierda, distintivo blanco **"0 downloads / nothing pasted in"** con icono rojo; subtítulo *"built from code by Claude"*. Detrás, la cara del personaje desenfocada.
- 5:05 — **"A REAL INTERIOR"**: camioneta azul claro con la **puerta del conductor abierta**, interior visible con asientos, un bidón rojo y la sierra naranja en la parte trasera.
- 5:20 — **"CRACKS & SMALL STONES"**: primer plano del asfalto con grietas y piedritas.
- 5:33 — **"THE WORLD REACTS"**: vista alta de la carretera recta entre campos, la camioneta a lo lejos; rótulos *"he cuts the road… / real grooves appear / sparks and dust"*.

**Código visible en pantalla (4:50, transcrito tal cual se lee en el fotograma):**
```
buildWorld(scene) {
  terrain(16000, 16000, wheatStrips);
  road(LEN, lanes: 2, shoulders);
  guardrails(dents: []);
  grass(blades: 90000);
  sky(clouds, sun, moon);
}
new PickupBody(); new CutoffSaw();
makeSign(); makeThermos();
```
Datos que se extraen de ese código: terreno de 16000×16000 con franjas de trigo; carretera de 2 carriles con arcenes; guardarraíles con lista de abolladuras (vacía al inicio); **90.000 briznas de hierba**; cielo con nubes, sol y luna; objetos construidos como clases/funciones (`PickupBody`, `CutoffSaw`, `makeSign`, `makeThermos`). Es código ilustrativo en pantalla — **no verificado** si es el código real del proyecto o una versión simplificada para el video.

**Detalles técnicos clave:**
- El mundo es **3D real y Claude construye cada cosa desde código; nada se descarga ni se pega**.
- Cada objeto se construye **parte por parte, así cada parte puede moverse por su cuenta**: puertas que se abren y revelan interior real (asientos, pedales, tablero, paneles gruesos), ruedas que giran, guardarraíl que se dobla al chocar, hoja de sierra que gira.
- **Textura en todo**: grietas y piedritas en la carretera, costuras en los asientos, suciedad y tornillos en el letrero; campos hasta el horizonte.
- **El mundo reacciona a la historia**: al cortar la carretera aparecen surcos reales con chispas y polvo; al chocar, el riel se dobla, el coche se abolla y la cámara tiembla.

### 5:38–6:32 — Lighting

**Lo que dice** (5:40–6:31):
> "Most creators use flat lighting, where everything is equally bright and there are barely any shadows. In my videos, there's a real sun in the sky, and everything gets its light from it. Objects cast real shadows on the ground, and clouds cast soft shadows that drift across the fields. Shiny objects like the cars, the saw, and the hard hat catch the light with small highlights. The scene also moves through time of day. Day turns into sunset, and sunset turns into a dark night, where the headlights light up the road, and everything around them stays dark. Here's the key part. The characters are lit by that same sun. Their shading and highlights follow wherever the light is coming from, so they always look like they belong in the scene. Even at night, their faces stay white and clean instead of turning muddy gray. And if something casts a shadow on a character, like a tree or a roof, that shadow lands on them too."

**Lo que se ve:**
- 5:40 — Diapositiva **"PART 6 / LIGHTING"** con icono de sol amarillo.
- 5:55 — **"CLOUD SHADOWS ON THE FIELDS"**: vista aérea de la carretera recta entre campos dorados (trigo) y verdes; se ven **manchas de sombra de nube a la deriva** sobre los campos; icono de nube azul arriba a la derecha.
- 6:08 — **"TIME OF DAY"** + rótulo *"headlights light the road, the rest stays dark"*: noche cerrada, camioneta verde lima vista desde atrás, **placa "SO 1142"**, luces traseras encendidas en rojo y el haz de los faros iluminando la carretera mientras todo lo demás queda oscuro.
- 6:20 — **"LIT BY THE SAME SUN"**: a la izquierda el personaje enfadado con gorra (sombra en un lado de la cara, highlight en el borde); a la derecha una cara blanca con sombra y un sol amarillo; rótulo *"so they belong in the scene"*.
- 6:28 — **"SHADOWS LAND ON THEM"**: el personaje con la bomba negra, sombra cruzándole el cuerpo.

**Detalles técnicos clave:**
- Hay un **sol real en el cielo** y todo recibe su luz; objetos con **sombras reales en el suelo**; **nubes con sombras suaves que se desplazan por los campos**.
- Objetos brillantes (coches, sierra, casco) atrapan la luz con pequeños highlights.
- La escena **avanza en hora del día**: día → atardecer → noche oscura, donde los faros iluminan la carretera y todo lo demás queda oscuro.
- Los personajes reciben **ese mismo sol**: su sombreado y highlights siguen de dónde viene la luz, así que siempre parecen pertenecer a la escena; **incluso de noche las caras se mantienen blancas y limpias en vez de volverse gris fangoso**; y si algo proyecta una sombra sobre un personaje (árbol, techo), esa sombra también cae sobre él.

### 6:32–7:27 — Camera and sound effects

**Lo que dice** (6:34–7:27):
> "The camera always follows the story. Whenever the voice talks about an object or something the character is doing, the camera smoothly zooms in on it, like the saw cutting the road, or the coffee spilling on the seat, and then eases back out. Every move is slow and smooth, with no sudden jumps. It also uses creative angles, right down at road level next to the grooves, high up looking down the highway, through the car's side window, and from the driver's own point of view. For sound, every effect is a real recording placed on the exact moment it happens on screen. You hear the saw when it cuts, cars driving past, the crunch when a car hits the rail, and the splash when the coffee goes everywhere. None of these sounds are generated by Claude. It downloads them straight from the internet, which is what makes them sound so realistic. The background music sits under the voice, loud enough to set the mood without covering what's being said."

**Lo que se ve:**
- 6:35 — **"THE CAMERA FOLLOWS THE STORY"**: vista alta de la carretera con la camioneta azul y un letrero amarillo **"WARNING / STAY AWAKE / DRIFTING KILLS"** al borde del camino.
- 6:45 — **"ZOOMS IN ON WHAT IS SAID"**: interior del coche, el personaje en el asiento trasero con expresión de sorpresa, un **termo verde derramado sobre el asiento** con el café regado; lista a la derecha: *"the voice mentions it… / the camera zooms in on it / the saw cutting the road / the coffee spilling"* (el segundo ítem marcado en amarillo).
- 7:00 — **"THE DRIVER'S POINT OF VIEW"**: POV nocturno desde el conductor — luna, carretera, volante y tablero.
- 7:15 — **"THE COFFEE SPLASH"** con icono de altavoz amarillo grande: mismo interior con el termo derramado.
- 7:23 — **"BACKGROUND MUSIC"**: dos barras verticales — **voice** (amarilla, casi llena) y **music** (morada, baja) — mezcla voz alta, música baja.

**Detalles técnicos clave:**
- **Cámara que sigue la historia**: cuando la voz menciona un objeto o una acción, la cámara hace **zoom suave** hacia eso (la sierra cortando, el café derramándose) y luego **vuelve con ease**; todos los movimientos son **lentos y suaves, sin saltos bruscos**.
- **Ángulos creativos**: a ras de carretera junto a los surcos, alto mirando la autopista, a través de la ventana lateral del coche, y desde el **POV del conductor**.
- **SFX = grabaciones reales** colocadas en el momento exacto en que ocurren en pantalla: la sierra al cortar, coches pasando, el crujido al chocar contra el riel, el chapoteo del café. **"None of these sounds are generated by Claude. It downloads them straight from the internet"** — es decir, el sistema descarga los SFX de internet (fuente exacta **no verificada**: no dice de qué sitio).
- La música de fondo queda **por debajo de la voz**: suficiente para ambientar sin tapar lo que se dice.

### 7:27–7:43 — Planning every scene

**Lo que dice** (7:29–7:42):
> "Now, when I have a video script, I plan every scene in full detail before anything gets made. That includes the camera moves, the angles, what each character does, and what happens on every line of the voice, because AI is only as smart as the person prompting it."

**Lo que se ve:**
- 7:28 — Captura de una ventana de chat de **Claude** con **miniaturas de escenas en la parte superior** (tira de thumbnails del corto) y un **párrafo largo y denso** de planificación; etiquetas amarillas a la derecha: *"camera moves"*, *"angles"*.
- 7:35 — Misma captura con más zoom al texto (ver transcripción parcial abajo).
- 7:40 — Diapositiva con la cita en grande: **"AI is only as smart as the person prompting it."** ("AI" en blanco, el resto en amarillo).

**Texto del prompt de planificación visible en pantalla (7:28 y 7:35, transcrito de lo legible en los fotogramas a 640×360; partes borrosas marcadas):**

> "@D:\YTA\gamingshorts cartoon11\audio.mp3" "@D:\YTA\gamingshorts cartoon11\script.txt" "@D:\YTA\gamingshorts cartoon15\The-Instinct-That-Saved-YTApp.mp4"
> "looks good, save that model, now lets do this vid."
> "on 1He cut rough grooves into the edge of the road, one after another." "we got our guy, one knee on the ground, cutting on the side of the road, but for this time, he is standing first after finishing cutting one, then moving a lil bit and get down to cut another one, make sure the ground is actually getting damaged."
> "and there should be existing cuts that he already made, and on the part "one after another" camera zooms out to show that he had a lot of progress, and his car is parked in the side of the road, then model a new pickup car with the rules and ways you did to model that same police car, then on "You see, there's a long, straight highway, cars keep drifting off the road and crashing" … "fade transitions into "where almost every night a car drifts off the road and crashes" … "the camera shakes" … "the backside view of that car that crashed slowly drifting towards the edge then swerving and crashing, then it fades to a view of a new car coming, "So the state puts up a giant warning sign," … "the crashes kept coming," then zooms out to show a car coming in and crashing at the guardrail in the side, like the 14 seconds of this target fixation reference, camera is looking at the same scene and just zooms out and a car crashes on the side of it, straight guardrail company, which has never been busted," which shows the guardrail company with guardrails repair stuff in the back of his pickup parked on the side of the road and grinning, and then the camera shows the …" [resto parcialmente legible / no verificado]

Datos que se extraen de esa captura:
- El flujo de trabajo del autor usa **archivos locales en `D:\YTA\gamingshorts`** (audio.mp3, script.txt y un video de referencia .mp4).
- El video de referencia se llama **`The-Instinct-That-Saved-YTApp.mp4`** (carpeta `cartoon15`) — ese parece ser el título/código interno del corto del árbol.
- El prompt de planificación es **un solo mensaje largo en prosa**, escena por escena, que describe: acción del personaje, posición de cámara, zooms, transiciones por fundido, *time-lapse* a la noche, sacudida de cámara en el choque, y referencias a otros videos ("like the 14 seconds of this target fixation reference").
- Se le pide a Claude **"save that model"** (guardar el modelo/personaje/mundo ya construido) antes de empezar el video nuevo — es decir, el mundo y el personaje se reutilizan entre videos.

**Detalle técnico clave:** planificar **cada escena con todo detalle antes de que se haga nada**: movimientos de cámara, ángulos, qué hace cada personaje y qué pasa en cada línea de la voz.

### 7:43–8:16 — The skill ($9.99)

**Lo que dice** (7:45–8:15):
> "If you want to skip the hard part and start making quality videos right away, the skill is available in my school community. It includes a guide on how to write your prompts so you get exactly the video you want. It also comes with two tools. The first is a camera editor, where you can change the camera moves and angles in your video. The second is a background music picker, where you watch the fully rendered video, try different tracks over it, and pick the one that fits best. And no, it's not free. I can't realistically help everyone who reaches out if it is, and I've put a lot of time and effort into getting it to this level of quality."

**Lo que se ve:**
- 7:45 — **"SKIP THE HARD PART"** en blanco grande; distintivo arriba a la derecha **"sk $9.99"**.
- 7:55 — **"+ 2 TOOLS"** en amarillo, con dos iconos: cámara de video (azul) y nota musical (morada).
- 8:05 — **"TOOL 2: BACKGROUND MUSIC PICKER"**: captura de la herramienta — a la izquierda el video renderizado (el personaje con la sierra en la carretera), a la derecha una lista de pistas con una barra de progreso; rótulos *"watch the fully rendered video / try different tracks over it"*. **La herramienta 1 (camera editor) no se muestra en funcionamiento en el video; solo se nombra.**
- 8:13 — **"WHY IT ISN'T FREE"** con icono de reloj amarillo y texto *"time & effort"*.

**Contenido de la skill según el autor:** guía para escribir prompts + **camera editor** (cambiar movimientos y ángulos de cámara) + **background music picker** (ver el video renderizado, probar pistas, elegir la que mejor encaje). Todo dentro de su comunidad de Skool. **No verificado:** no se compró, así que no se puede confirmar qué incluye realmente, cómo funciona el editor, ni si el resultado es el prometido.

### 8:16–8:20 — Outro

**Lo que dice** (8:16–8:19): *"That's all for today. Make sure to like and subscribe. See you in the next one."*
**Lo que se ve:** diapositiva azul oscuro con **"THAT'S ALL FOR TODAY"** en blanco.

---

## 5. Inventario técnico exhaustivo (todo lo que el autor afirma, con timestamp)

### 5.1 Stack y método general
| Afirmación | Timestamp | Cita |
|---|---|---|
| Solo Claude, en su propio PC, con three.js | Descripción | "Made on my own PC with three.js. No AI video generator, no character sheets." |
| Sin generador de video IA | Descripción / título | "No AI video generator, no character sheets." |
| Sin character sheets | Descripción | ídem |
| Videos de Rick Clips: ≥1M de vistas/día | 0:03–0:07 | "His AI videos get at least a million views every day." |

### 5.2 Personajes y sombreado (0:55–1:32)
- Character sheets = sets de poses pre-dibujadas → movimiento limitado (0:57–1:04).
- Cara de los demás: un solo color plano, un solo relleno sólido (1:08–1:14).
- Su cara: **blanco puro, cell shading en un lado, pequeño highlight en el borde** (1:16–1:21).
- El sombreado **sigue la fuente de luz**; si la luz se mueve o el personaje gira, el sombreado se mueve con él (1:21–1:29).

### 5.3 Expresiones (1:32–2:20)
- Los demás: set fijo (happy / sad / angry) y nada más (1:34–1:40).
- Él da a Claude **caras de referencia sin restringirlo** (1:46–1:49).
- Cada expresión se dibuja según **lo que siente el personaje en ese momento exacto** (1:50–1:54).
- **Mezcla de emociones** (ej. ligeramente sorprendido + ligeramente preocupado) → expresiones que no existen en las referencias (1:55–2:02).
- Cambio de emoción: **transición en varios fotogramas**, sin salto (2:03–2:09).
- **Las cejas se mueven primero, la boca después** (2:10–2:12).
- Cambio de forma de ojos **escondido dentro de un parpadeo** (2:12–2:16).
- La cabeza añade **un pequeño rebote** para que el cambio se sienta natural (2:16–2:19).

### 5.4 Ropa y accesorios (2:20–3:25)
- Ropa de los demás: siempre de frente a cámara o salto brusco de ángulo al girar (2:22–2:28).
- Silueta siempre de frente; ropa envuelta en una **forma redonda invisible** (2:30–2:36).
- Al girar, la ropa gira con el personaje; **rayas, botones, corbata y bolsillos se desplazan al lado y se comprimen en el borde** (2:37–2:47).
- Ropa iluminada con la misma luz de la escena: un lado más claro, otro más oscuro, **brillo suave, highlight fino en el borde, líneas de pliegue** (2:47–3:00).
- Sombras de árbol o techo **caen también sobre la ropa** (3:00–3:06).
- Gorros y pelo **redibujados cada fotograma** según la inclinación de la cabeza; se inclinan y rotan con ella; con sus propios highlights (3:08–3:15).
- Objetos sostenidos (sierra, volante) **existen como objetos 3D reales**; las manos aterrizan y agarran (3:16–3:24).

### 5.5 Movimiento (3:25–4:32)
- Los demás: casi siempre de pie, piernas rectas, solo las poses dibujadas; no pueden arrodillarse, sentarse, agacharse ni recoger cosas de forma convincente (3:31–3:41).
- **Esqueleto 3D subyacente: caderas, pecho, cabeza, rodillas, codos, manos, pies** (3:46–3:53).
- El esqueleto se mueve por el espacio 3D como un cuerpo real (3:54–3:57).
- **Pies plantados donde pisan, sin deslizar** (3:57–4:00).
- Rodillas y codos doblan como articulaciones reales; manos llegan a los objetos reales (4:01–4:06).
- Personaje **redibujado en 2D, fresco, en cada fotograma**: cuerpo, brazos, piernas, ropa, cara y gorro (4:07–4:19).
- Acciones demostradas: arrodillarse para cortar la carretera, sentarse en el coche con rodillas dobladas y manos en el volante, saltar, caer, blandir un martillo (4:22–4:31).

### 5.6 Fondos y objetos (4:32–5:38)
- Fondos de otros: colores planos, sin textura, formas muy simples (4:35–4:41).
- Su mundo es **3D real; Claude construye cada cosa desde código; nada se descarga ni se pega** (4:41–4:49).
- Objetos: carretera, guardarraíles, campos, coches, letreros, sierra, **hasta el termo de café** (4:50–4:56).
- Cada objeto parte por parte → **cada parte puede moverse por su cuenta** (4:58–5:03).
- Puertas que se abren revelan interior real: asientos, pedales, tablero, paneles gruesos (5:03–5:09).
- Ruedas giran; guardarraíl se dobla al chocar; hoja de sierra gira (5:10–5:15).
- Texturas: grietas y piedritas en la carretera; costuras en asientos; suciedad y tornillos en el letrero; campos hasta el horizonte (5:15–5:26).
- El mundo reacciona: surcos reales + chispas y polvo al cortar; choque → riel doblado, coche abollado, cámara que tiembla (5:27–5:37).
- Código en pantalla: terreno 16000×16000 con franjas de trigo; carretera 2 carriles con arcenes; guardarraíles con `dents: []`; **90.000 briznas de hierba**; cielo con nubes, sol y luna; `PickupBody`, `CutoffSaw`, `makeSign`, `makeThermos` (4:50, ver §4).

### 5.7 Iluminación (5:38–6:32)
- Los demás: luz plana, todo igual de brillante, casi sin sombras (5:40–5:45).
- **Sol real en el cielo**; todo recibe su luz (5:45–5:49).
- Objetos con sombras reales en el suelo; **nubes con sombras suaves que se desplazan por los campos** (5:50–5:55).
- Objetos brillantes (coches, sierra, casco) con pequeños highlights (5:56–6:01).
- **Ciclo de hora del día**: día → atardecer → noche oscura con faros que iluminan la carretera y el resto oscuro (6:01–6:10).
- Personajes iluminados por **ese mismo sol**; sombreado y highlights siguen la luz; siempre parecen pertenecer a la escena (6:11–6:21).
- De noche las caras se mantienen **blancas y limpias, no gris fangoso** (6:21–6:25).
- Sombras de árbol/techo caen también sobre los personajes (6:26–6:31).

### 5.8 Cámara y sonido (6:32–7:27)
- La cámara **siempre sigue la historia** (6:34–6:36).
- Cuando la voz menciona un objeto/acción, **zoom suave** hacia eso (sierra cortando, café derramándose) y luego **ease back** (6:36–6:47).
- Movimientos **lentos y suaves, sin saltos bruscos** (6:47–6:51).
- Ángulos: a ras de carretera junto a los surcos; alto mirando la autopista; por la ventana lateral; **POV del conductor** (6:51–7:01).
- SFX = **grabaciones reales en el momento exacto**: sierra al cortar, coches pasando, crujido al chocar con el riel, chapoteo del café (7:01–7:14).
- **"None of these sounds are generated by Claude. It downloads them straight from the internet"** (7:15–7:21). Fuente exacta de descarga **no verificada**.
- Música de fondo **por debajo de la voz**: ambienta sin tapar (7:21–7:27).

### 5.9 Planificación (7:27–7:43)
- Planifica **cada escena con todo detalle antes de que se haga nada** (7:29–7:32).
- Incluye: movimientos de cámara, ángulos, qué hace cada personaje, qué pasa en cada línea de la voz (7:33–7:39).
- Principio: **"AI is only as smart as the person prompting it"** (7:39–7:42).
- Flujo visible: archivos locales `D:\YTA\gamingshorts` (audio.mp3 + script.txt + video de referencia .mp4); orden a Claude: *"looks good, save that model, now lets do this vid"* (ver §4).

### 5.10 La skill de pago (7:43–8:16)
- Disponible en su comunidad de Skool; incluye **guía de prompts** + **2 herramientas**: (1) **camera editor** — cambiar movimientos y ángulos; (2) **background music picker** — ver el video renderizado, probar pistas, elegir la que mejor encaje (7:45–8:06).
- **No es gratis**: *"I can't realistically help everyone who reaches out if it is, and I've put a lot of time and effort into getting it to this level of quality"* (8:07–8:15).
- Precio: descripción $9 vs capítulo/badge $9.99 — **discrepancia no resuelta** (ver §1).

---

## 6. Cómo se ve el propio video explicativo (estilo de presentación)

Observado en los 52 fotogramas:
- Fondo **azul marino oscuro** en todo el video; las secciones se abren con diapositivas de título en blanco grande ("PART 5 BACKGROUNDS & OBJECTS", "PART 6 LIGHTING") con icono circular amarillo.
- **Etiquetas en píldora amarilla** con texto negro en mayúsculas en la esquina superior izquierda de casi cada segmento ("1 CHARACTERS", "FLAT CHARACTERS", "LIGHT-FOLLOWING SHADING", "CHANGING FACES", "HIDDEN IN A BLINK", "SHADOWS FALL ON THE CLOTHES", "IT MOVES IN 3D", "DRAWN IN 2D, EVERY FRAME", "THE WORLD REACTS", "CLOUD SHADOWS ON THE FIELDS", "TIME OF DAY", "THE CAMERA FOLLOWS THE STORY", "THE DRIVER'S POINT OF VIEW", "THE COFFEE SPLASH", "BACKGROUND MUSIC", etc.).
- **Subtítulos quemados** en la parte inferior: blanco con borde oscuro, **palabra clave en amarillo** en cada frase.
- Los clips del corto se muestran **en vertical 9:16 centrados**, con el fondo oscuro a los lados; a veces con rótulos de lista a la derecha (con viñetas numeradas o con icono).
- Comparaciones lado a lado con píldoras **"OTHERS" (roja)** vs **"MINE" (verde)** y **"VS"** amarillo.
- El autor nunca aparece en cámara: todo es voz en off + diapositivas + clips del corto + capturas de código y de Claude.
- Transiciones con fundido a oscuro entre secciones (varios fotogramas muestreados cayeron en fundidos: 0:30, 0:58, 1:30, 1:45, 1:55, etc.).

---

## 7. Lo que el autor NO muestra / NO dice (no verificado)

- **El código completo** del proyecto: solo se ve un fragmento ilustrativo de `buildWorld` (§4). No se ve cómo Claude dibuja los fotogramas 2D, cómo se renderiza el video final, ni qué programa/herramienta une three.js con el dibujo 2D.
- **Los prompts exactos** de la skill: solo se ve un fragmento del prompt de planificación de un video; la guía de prompts es de pago.
- **El camera editor en funcionamiento**: se nombra, pero en el video solo se muestra la captura del **music picker**; del editor de cámara no se ve ni una captura.
- **Resolución, fps y tiempo de render** del corto final: no se mencionan en el video ni en la descripción. **No verificado.**
- **De dónde descarga los SFX** ("straight from the internet"): no nombra ningún sitio ni biblioteca. **No verificado.**
- **Si el método funciona tal como se promete**: no se compró la skill; la calidad real del sistema solo se puede juzgar por los clips de ejemplo que el propio autor eligió mostrar.
- **El corto completo del árbol**: solo se ven fragmentos (~10 s de voz en off del corto). El archivo de referencia se llama `The-Instinct-That-Saved-YTApp.mp4` — **no verificado** si ese es el título público del corto en el canal del autor.
- **El precio real de la skill**: $9 (descripción) vs $9.99 (capítulo y distintivo en pantalla). **Discrepancia no resuelta.**

---

## 8. Archivos de este análisis (en `~/workspace/ricks-clips-skill/video-fuente/`)

- `87qq6Mzz2D8.mp4` — video descargado (640×360, 30 fps, 17,28 MiB).
- `meta.json` — metadatos completos de yt-dlp (título, descripción, capítulos, vistas, likes).
- `audio_16k.wav` — audio extraído a 16 kHz mono para transcribir.
- `transcript_small.txt` — transcripción completa faster-whisper small: texto corrido + 189 segmentos con timestamps + timestamps por palabra.
- `transcribir_words.py` — script usado para transcribir (faster-whisper, word timestamps).
- `frames/` — 52 fotogramas JPG (`<capítulo>_<segundo>s.jpg`).
- `INFORME_VIDEO_87qq6Mzz2D8.md` — este informe.

---

## 9. Transcripción completa

Texto corrido (faster-whisper small, inglés; ver notas de fiabilidad en §2):

> If you clicked on this video, you probably know who Rick Clips is. His AI videos get at least a million views every day. And in this video, I'll show you how to make videos that come genuinely close to his quality. Before you write me off as another YouTube guru who promises Rick-level videos and delivers nothing close, let me show you the results. Here's a video I made myself. And here's a side-by-side comparison. You clicked a tree beside an empty road, cars will steer right into it! You see, the road runs dead straight for miles, and the only thing beside it is this one tree. But somehow, somebody hits it every- I'll walk you through how I achieve this quality, and how you can make these videos yourself. I've also built tools into the skill that let you shape the video exactly the way you want it. So, stay until the end. So, what's the real difference between my videos and everyone else's? Let's start with the characters. Most creators rely on character sheets, which are sets of pre-drawn poses of the character. Because of that, every movement is limited. And I'll show you exactly what that means shortly. Their characters are also usually a single flat color. The entire face is one solid fill, which is what makes it look flat. Now, look at mine. The face is pure white, with cell shading on one side and a small highlight along the edge. That shading isn't fixed in one spot. It follows the light source in the scene. So, if the light moves or the character turns, the shading moves with it. That's what keeps the character from looking flat. Next, expressions. Others use a fixed set of faces. One for happy, one for sad, one for angry, and that's it. This gives the character limited expressions, and it shows. My approach is different. I give Claude reference faces to work from, but it isn't restricted to them. Claude draws every expression based on what the character is feeling in that exact moment. It can even blend emotions, like slightly surprised and slightly worried at the same time, which produces expressions that don't exist in the references at all. When the emotion changes, the face doesn't snap from one expression to the next. It transitions across several frames. The eyebrows move first and the mouth follows. If the eyes need to change shape, the switch is hidden inside a blink, and the head adds a small bounce so the change feels natural. Now, clothes and accessories. In most videos, the clothing either always faces the camera or flips abruptly from one angle to another when the character turns. Here's how I handle it. The body shape always faces the camera, but the clothing is drawn as if it's wrapped around a round invisible form underneath. When the character turns, the clothes turn with them. The stripes, buttons, tie, and pockets shift toward the side and compress near the edge, just like real clothing on a real body. The clothing is also lit by the same light as the rest of the scene. One side is slightly brighter and the other slightly darker, with a soft sheen, a thin highlight along the edge where the light hits, and subtle fold lines where the fabric would bunch up. If something casts a shadow on the character, like a tree or a roof, that shadow falls across the clothing too. Accessories follow the same logic. Hats and hair are redrawn every frame to match the tilt of the head, so they lean and rotate with it, and they get their own highlights. When a character holds something, like a saw or a steering wheel, that object exists as a real 3D object in the scene, and the hands land on it and grip it. Then, character movement. Others use character sheets for movement as well, and that creates the same limitations. The character is almost always standing, the legs stay straight, and the only poses available are the ones that were drawn, so it can't convincingly kneel, sit, crouch, or pick something up. My approach is built around how the arms, legs, and body are animated. Every character has an underlying 3D skeleton, with hips, chest, head, knees, elbows, hands, and feet. That skeleton moves through 3D space like a real body. The feet stay planted where they step, so there's no sliding. The knees and elbows bend the way real joints do, and the hands reach the actual objects they're interacting with. On top of that skeleton, the character is drawn in 2D, fresh, on every single frame. The body, arms, legs, clothing, face, and hat are all redrawn to match the pose for that exact frame. That means the character can do almost anything. Kneel down to cut the road, sit in a car with bent knees and hands on the wheel, jump, fall, or swing a hammer, all while still looking like a clean 2D cartoon. Next, backgrounds and objects. Other creators use 3D backgrounds too, but they're mostly flat colors with no texture and very simple shapes. In my videos, the whole world is real 3D, and Claude builds every single thing in it from code. Nothing is downloaded or pasted in. The road, the guardrails, the fields, the cars, the signs, the saw, even the coffee thermos. All of it is built from scratch. Because Claude builds each object part by part, every part can move on its own. Car doors open to reveal a real interior, with seats, pedals, a dashboard, and thick door panels. The wheels turn. A guardrail bends when a car hits it. The saw's blade spins. Everything has texture too. The road has cracks and small stones. The seats have stitching. The sign has dirt and bolts on it. And the fields stretch all the way to the horizon. The world also reacts to the story. When he cuts the road, real grooves appear, along with sparks and dust. When a car crashes, the rail bends. The car gets dented and the camera shakes. Now, lighting. Most creators use flat lighting, where everything is equally bright and there are barely any shadows. In my videos, there's a real sun in the sky, and everything gets its light from it. Objects cast real shadows on the ground, and clouds cast soft shadows that drift across the fields. Shiny objects like the cars, the saw, and the hard hat catch the light with small highlights. The scene also moves through time of day. Day turns into sunset, and sunset turns into a dark night, where the headlights light up the road, and everything around them stays dark. Here's the key part. The characters are lit by that same sun. Their shading and highlights follow wherever the light is coming from, so they always look like they belong in the scene. Even at night, their faces stay white and clean instead of turning muddy gray. And if something casts a shadow on a character, like a tree or a roof, that shadow lands on them too. Finally, camera and sound effects. The camera always follows the story. Whenever the voice talks about an object or something the character is doing, the camera smoothly zooms in on it, like the saw cutting the road, or the coffee spilling on the seat, and then eases back out. Every move is slow and smooth, with no sudden jumps. It also uses creative angles, right down at road level next to the grooves, high up looking down the highway, through the car's side window, and from the driver's own point of view. For sound, every effect is a real recording placed on the exact moment it happens on screen. You hear the saw when it cuts, cars driving past, the crunch when a car hits the rail, and the splash when the coffee goes everywhere. None of these sounds are generated by Claude. It downloads them straight from the internet, which is what makes them sound so realistic. The background music sits under the voice, loud enough to set the mood without covering what's being said. Now, when I have a video script, I plan every scene in full detail before anything gets made. That includes the camera moves, the angles, what each character does, and what happens on every line of the voice, because AI is only as smart as the person prompting it. If you want to skip the hard part and start making quality videos right away, the skill is available in my school community. It includes a guide on how to write your prompts so you get exactly the video you want. It also comes with two tools. The first is a camera editor, where you can change the camera moves and angles in your video. The second is a background music picker, where you watch the fully rendered video, try different tracks over it, and pick the one that fits best. And no, it's not free. I can't realistically help everyone who reaches out if it is, and I've put a lot of time and effort into getting it to this level of quality. That's all for today. Make sure to like and subscribe. See you in the next one.

### Segmentos con timestamps (189 segmentos; el listado completo está en `transcript_small.txt`, sección `--- SEGMENTS ---`)

Los segmentos cubren de 0:00 a 8:19. Los hitos por capítulo:

- Intro (0:00–0:19): segmentos 0:00–3:52, 3:86–7:32, 7:62–12:04, 12:52–16:90, 16:90–21:02.
- Mi video vs suyo (0:19–0:52): 29:50–30:68, 30:68–34:28, 34:38–36:82, 36:82–39:24, 39:52–41:54, 41:54–43:48, 43:70–45:48, 45:96–50:14, 50:38–51:46.
- La diferencia real (0:52–0:55): 51:92–55:68, 56:06–57:12.
- Personajes y sombreado (0:55–1:32): 57:78–59:74 … 90:06–92:12.
- Expresiones (1:32–2:20): 92:62–93:76 … 136:48–139:50.
- Ropa y accesorios (2:20–3:25): 140:08–141:50 … 202:98–204:98.
- Movimiento (3:25–4:32): 205:50–206:72 … 269:40–272:10.
- Fondos y objetos (4:32–5:38): 272:78–274:66 … 335:90–337:94.
- Iluminación (5:38–6:32): 338:72–339:48 … 388:38–391:60.
- Cámara y SFX (6:32–7:27): 392:16–393:98 … 445:54–447:18.
- Planificación (7:27–7:43): 447:74–449:08 … 459:46–462:68.
- La skill (7:43–8:16): 463:08–464:28 … 494:04–495:78.
- Outro (8:16–8:20): 496:16–496:98, 496:98–498:56, 499:02–499:82.

*(Nota: entre 21:02 y 29:50 no hay voz — son ~8,5 s de video del corto sin narración del autor, solo la música/acción; y entre 499:82 y 500:11 no hay más audio.)*

### Listado completo de segmentos (189)

```
[   0.00 -    3.52] If you clicked on this video, you probably know who Rick Clips is.
[   3.86 -    7.32] His AI videos get at least a million views every day.
[   7.62 -   12.04] And in this video, I'll show you how to make videos that come genuinely close to his quality.
[  12.52 -   16.90] Before you write me off as another YouTube guru who promises Rick-level videos and delivers
[  16.90 -   21.02] nothing close, let me show you the results. Here's a video I made myself.
[  29.50 -   30.68] And here's a side-by-side comparison.
[  30.68 -   34.28] You clicked a tree beside an empty road, cars will steer right into it!
[  34.38 -   36.82] You see, the road runs dead straight for miles,
[  36.82 -   39.24] and the only thing beside it is this one tree.
[  39.52 -   41.54] But somehow, somebody hits it every-
[  41.54 -   43.48] I'll walk you through how I achieve this quality,
[  43.70 -   45.48] and how you can make these videos yourself.
[  45.96 -   50.14] I've also built tools into the skill that let you shape the video exactly the way you want it.
[  50.38 -   51.46] So, stay until the end.
[  51.92 -   55.68] So, what's the real difference between my videos and everyone else's?
[  56.06 -   57.12] Let's start with the characters.
[  57.78 -   59.74] Most creators rely on character sheets,
[  60.02 -   62.40] which are sets of pre-drawn poses of the character.
[  62.82 -   64.96] Because of that, every movement is limited.
[  64.96 -   67.38] And I'll show you exactly what that means shortly.
[  67.98 -   70.70] Their characters are also usually a single flat color.
[  71.08 -   74.82] The entire face is one solid fill, which is what makes it look flat.
[  75.32 -   76.20] Now, look at mine.
[  76.70 -   79.72] The face is pure white, with cell shading on one side
[  79.72 -   81.48] and a small highlight along the edge.
[  81.90 -   83.78] That shading isn't fixed in one spot.
[  84.10 -   85.80] It follows the light source in the scene.
[  86.04 -   89.76] So, if the light moves or the character turns, the shading moves with it.
[  90.06 -   92.12] That's what keeps the character from looking flat.
[  92.62 -   93.76] Next, expressions.
[  94.38 -   96.22] Others use a fixed set of faces.
[  96.72 -  100.36] One for happy, one for sad, one for angry, and that's it.
[ 100.78 -  103.94] This gives the character limited expressions, and it shows.
[ 104.58 -  105.72] My approach is different.
[ 106.14 -  109.66] I give Claude reference faces to work from, but it isn't restricted to them.
[ 110.06 -  114.58] Claude draws every expression based on what the character is feeling in that exact moment.
[ 115.00 -  119.64] It can even blend emotions, like slightly surprised and slightly worried at the same time,
[ 119.82 -  122.94] which produces expressions that don't exist in the references at all.
[ 122.94 -  127.24] When the emotion changes, the face doesn't snap from one expression to the next.
[ 127.50 -  129.48] It transitions across several frames.
[ 130.00 -  132.10] The eyebrows move first and the mouth follows.
[ 132.64 -  136.04] If the eyes need to change shape, the switch is hidden inside a blink,
[ 136.48 -  139.50] and the head adds a small bounce so the change feels natural.
[ 140.08 -  141.50] Now, clothes and accessories.
[ 142.16 -  145.04] In most videos, the clothing either always faces the camera
[ 145.04 -  148.52] or flips abruptly from one angle to another when the character turns.
[ 149.00 -  149.98] Here's how I handle it.
[ 150.34 -  152.38] The body shape always faces the camera,
[ 152.38 -  156.98] but the clothing is drawn as if it's wrapped around a round invisible form underneath.
[ 157.40 -  159.90] When the character turns, the clothes turn with them.
[ 160.32 -  165.32] The stripes, buttons, tie, and pockets shift toward the side and compress near the edge,
[ 165.56 -  167.34] just like real clothing on a real body.
[ 167.76 -  170.70] The clothing is also lit by the same light as the rest of the scene.
[ 171.12 -  175.18] One side is slightly brighter and the other slightly darker, with a soft sheen,
[ 175.42 -  177.58] a thin highlight along the edge where the light hits,
[ 177.82 -  180.18] and subtle fold lines where the fabric would bunch up.
[ 180.18 -  183.92] If something casts a shadow on the character, like a tree or a roof,
[ 184.26 -  186.20] that shadow falls across the clothing too.
[ 186.72 -  188.34] Accessories follow the same logic.
[ 188.86 -  192.48] Hats and hair are redrawn every frame to match the tilt of the head,
[ 192.66 -  195.72] so they lean and rotate with it, and they get their own highlights.
[ 196.32 -  199.42] When a character holds something, like a saw or a steering wheel,
[ 199.68 -  202.78] that object exists as a real 3D object in the scene,
[ 202.98 -  204.98] and the hands land on it and grip it.
[ 205.50 -  206.72] Then, character movement.
[ 207.30 -  209.38] Others use character sheets for movement as well,
[ 209.38 -  211.24] and that creates the same limitations.
[ 211.80 -  214.92] The character is almost always standing, the legs stay straight,
[ 215.20 -  217.58] and the only poses available are the ones that were drawn,
[ 217.98 -  221.92] so it can't convincingly meal, sit, crouch, or pick something up.
[ 222.38 -  226.22] My approach is built around how the arms, legs, and body are animated.
[ 226.68 -  229.14] Every character has an underlying 3D skeleton,
[ 229.50 -  233.70] with hips, chest, head, knees, elbows, hands, and feet.
[ 234.16 -  237.26] That skeleton moves through 3D space like a real body.
[ 237.26 -  240.46] The feet stay planted where they step, so there's no sliding.
[ 241.00 -  243.42] The knees and elbows bend the way real joints do,
[ 243.62 -  246.70] and the hands reach the actual objects they're interacting with.
[ 247.10 -  250.16] On top of that skeleton, the character is drawn in 2D,
[ 250.46 -  252.28] fresh, on every single frame.
[ 252.78 -  256.44] The body, arms, legs, clothing, face, and hat
[ 256.44 -  259.80] are all redrawn to match the pose for that exact frame.
[ 260.18 -  262.36] That means the character can do almost anything.
[ 262.80 -  264.14] Kneel down to cut the road,
[ 264.42 -  266.80] sit in a car with bent knees and hands on the wheel,
[ 266.80 -  269.06] jump, fall, or swing a hammer,
[ 269.40 -  272.10] all while still looking like a clean 2D cartoon.
[ 272.78 -  274.66] Next, backgrounds and objects.
[ 275.26 -  277.24] Other creators use 3D backgrounds too,
[ 277.46 -  281.10] but they're mostly flat colors with no texture and very simple shapes.
[ 281.60 -  284.52] In my videos, the whole world is real 3D,
[ 284.76 -  287.42] and Claude builds every single thing in it from code.
[ 287.80 -  289.84] Nothing is downloaded or pasted in.
[ 290.26 -  293.18] The road, the guardrails, the fields, the cars,
[ 293.50 -  296.24] the signs, the saw, even the coffee thermos.
[ 296.24 -  297.98] All of it is built from scratch.
[ 298.54 -  301.28] Because Claude builds each object part by part,
[ 301.60 -  303.24] every part can move on its own.
[ 303.66 -  306.12] Car doors open to reveal a real interior,
[ 306.40 -  309.70] with seats, pedals, a dashboard, and thick door panels.
[ 310.30 -  311.06] The wheels turn.
[ 311.56 -  313.54] A guardrail bends when a car hits it.
[ 313.96 -  315.18] The saw's blade spins.
[ 315.98 -  317.36] Everything has texture too.
[ 317.80 -  319.72] The road has cracks and small stones.
[ 320.28 -  321.22] The seats have stitching.
[ 321.80 -  323.68] The sign has dirt and bolts on it.
[ 323.68 -  326.38] And the fields stretch all the way to the horizon.
[ 327.00 -  328.70] The world also reacts to the story.
[ 329.24 -  331.40] When he cuts the road, real grooves appear,
[ 331.62 -  332.98] along with sparks and dust.
[ 333.52 -  335.54] When a car crashes, the rail bends.
[ 335.90 -  337.94] The car gets dented and the camera shakes.
[ 338.72 -  339.48] Now, lighting.
[ 340.14 -  341.80] Most creators use flat lighting,
[ 342.02 -  345.06] where everything is equally bright and there are barely any shadows.
[ 345.62 -  347.98] In my videos, there's a real sun in the sky,
[ 348.18 -  349.86] and everything gets its light from it.
[ 350.22 -  352.32] Objects cast real shadows on the ground,
[ 352.32 -  355.72] and clouds cast soft shadows that drift across the fields.
[ 356.14 -  359.22] Shiny objects like the cars, the saw, and the hard hat
[ 359.22 -  361.00] catch the light with small highlights.
[ 361.54 -  363.42] The scene also moves through time of day.
[ 363.86 -  367.34] Day turns into sunset, and sunset turns into a dark night,
[ 367.52 -  369.04] where the headlights light up the road,
[ 369.20 -  370.92] and everything around them stays dark.
[ 371.42 -  372.24] Here's the key part.
[ 372.62 -  374.98] The characters are lit by that same sun.
[ 375.46 -  378.60] Their shading and highlights follow wherever the light is coming from,
[ 378.74 -  381.00] so they always look like they belong in the scene.
[ 381.00 -  384.02] Even at night, their faces stay white and clean
[ 384.02 -  385.58] instead of turning muddy gray.
[ 386.06 -  388.12] And if something casts a shadow on a character,
[ 388.38 -  391.60] like a tree or a roof, that shadow lands on them too.
[ 392.16 -  393.98] Finally, camera and sound effects.
[ 394.54 -  396.42] The camera always follows the story.
[ 396.88 -  398.56] Whenever the voice talks about an object
[ 398.56 -  400.14] or something the character is doing,
[ 400.50 -  402.52] the camera smoothly zooms in on it,
[ 402.68 -  404.04] like the saw cutting the road,
[ 404.22 -  405.76] or the coffee spilling on the seat,
[ 406.02 -  407.52] and then eases back out.
[ 407.94 -  409.90] Every move is slow and smooth,
[ 409.90 -  411.26] with no sudden jumps.
[ 411.74 -  413.26] It also uses creative angles,
[ 413.72 -  415.66] right down at road level next to the grooves,
[ 416.04 -  417.56] high up looking down the highway,
[ 418.04 -  419.22] through the car's side window,
[ 419.52 -  421.42] and from the driver's own point of view.
[ 421.90 -  424.42] For sound, every effect is a real recording
[ 424.42 -  426.98] placed on the exact moment it happens on screen.
[ 427.44 -  428.78] You hear the saw when it cuts,
[ 429.18 -  430.18] cars driving past,
[ 430.58 -  432.16] the crunch when a car hits the rail,
[ 432.44 -  434.56] and the splash when the coffee goes everywhere.
[ 435.06 -  437.16] None of these sounds are generated by Claude.
[ 437.42 -  439.20] It downloads them straight from the internet,
[ 439.20 -  441.32] which is what makes them sound so realistic.
[ 441.96 -  443.96] The background music sits under the voice,
[ 444.30 -  445.54] loud enough to set the mood
[ 445.54 -  447.18] without covering what's being said.
[ 447.74 -  449.08] Now, when I have a video script,
[ 449.42 -  451.64] I plan every scene in full detail
[ 451.64 -  452.98] before anything gets made.
[ 453.34 -  454.60] That includes the camera moves,
[ 454.88 -  456.78] the angles, what each character does,
[ 457.02 -  459.22] and what happens on every line of the voice,
[ 459.46 -  461.42] because AI is only as smart
[ 461.42 -  462.68] as the person prompting it.
[ 463.08 -  464.28] If you want to skip the hard part
[ 464.28 -  466.46] and start making quality videos right away,
[ 466.72 -  468.84] the skill is available in my school community.
[ 468.84 -  471.20] It includes a guide on how to write your prompts
[ 471.20 -  473.36] so you get exactly the video you want.
[ 473.66 -  475.12] It also comes with two tools.
[ 475.54 -  476.92] The first is a camera editor,
[ 477.16 -  478.50] where you can change the camera moves
[ 478.50 -  479.56] and angles in your video.
[ 479.96 -  481.86] The second is a background music picker,
[ 482.02 -  483.66] where you watch the fully rendered video,
[ 484.00 -  485.14] try different tracks over it,
[ 485.34 -  486.60] and pick the one that fits best.
[ 487.04 -  488.78] And no, it's not free.
[ 489.18 -  491.50] I can't realistically help everyone who reaches out
[ 491.50 -  492.02] if it is,
[ 492.22 -  494.04] and I've put a lot of time and effort
[ 494.04 -  495.78] into getting it to this level of quality.
[ 496.16 -  496.98] That's all for today.
[ 496.98 -  498.56] Make sure to like and subscribe.
[ 499.02 -  499.82] See you in the next one.
```
