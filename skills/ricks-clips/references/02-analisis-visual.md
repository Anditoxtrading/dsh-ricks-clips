# Análisis visual fotograma por fotograma — Ricks Clips (@RicksClips3000), top 20 Shorts

Fecha: 25 de noviembre de 2026. Complemento visual del informe narrativo
`~/workspace/ricks-clips-3000/ANALISIS_RicksClips3000.md` (19-11-2026). Este informe es
**solo lo visual, medido en los fotogramas**; no repite el análisis de guion.

## 0. Método (cómo se midió, para que sea reproducible)

- **Fuente:** los 20 mp4 locales en `~/workspace/ricks-clips-3000/videos/` (12 a 608×1080
  AV1, 8 a 360×640 h264 — los 8 son los re-descargados con cliente Android; todos a 30 fps).
- **Frames extraídos:** 1.883 fotogramas en `frames/<NN>/` — 1 fps (`s_###.jpg`), 4 fps en
  los primeros 5 s (`d0_###.jpg`) y 4 fps en ±3 s alrededor del "You see" (`dR_###.jpg`).
  Script: `medir.py` (ffmpeg + numpy + PIL; sin OpenCV).
- **Mediciones automáticas por video:** duración/resolución/fps (ffprobe); brillo y saturación
  medios (HSV en los frames 1 fps); paleta dominante (cuantización a 8 niveles); desplazamiento
  global de cámara por correlación de fase entre fotogramas consecutivos a 2 fps (160×90);
  diferencia media entre fotogramas en la zona del personaje (centro, 25–75 % ancho, 20–90 %
  alto) vs. franja superior del fondo; detección de cortes con `ffmpeg select='gt(scene,0.35)'`
  **y** escaneo de diferencia entre fotogramas consecutivos a 30 fps en los 20 videos.
- **Inspección visual:** ~95 fotogramas leídos con `muse.read` — los 3 por video ya existentes
  en `ricks-clips-3000/frames/` (15 %, 50 %, 85 %), más inicio (0–5 s a 4 fps), revelación
  (±3 s a 4 fps) y final de los videos clave, más una prueba a 30 fps del cambio de subtítulo
  (#02, 0,70–1,10 s) y de la animación de la boca (#02, #05).
- **Tiempos de "You see":** extraídos de las transcripciones con segmentos
  (`transcripciones/*.txt`).

## 1. El hallazgo central: NO hay cortes. Es una sola cámara 3D que vuela

El dato que cambia todo lo que se creía de la edición de este canal:

| Prueba | Resultado |
|---|---|
| Pares de fotogramas consecutivos a 30 fps escaneados (20 videos) | ~30.000 pares |
| Pares con diferencia > 0,30 (umbral típico de corte duro) en los 17 de la fórmula | **0** |
| Diferencia máxima entre 2 fotogramas consecutivos, fórmula (17 videos) | 0,105–0,299 |
| Cortes duros medidos en los 17 videos de la fórmula | **0** |
| "Escenas" según `ffmpeg scene>0,35` (detecta los whip-moves, no cortes) | 2–7 por video de ~60 s |

Lo que parecen cortes son **movimientos rápidos de cámara de 0,3–1,0 s** ("whip-moves"):
la diferencia entre fotogramas sube a 0,10–0,19 durante 3–10 fotogramas seguidos y baja,
nunca un salto en un solo fotograma. Ejemplo medido, #01 0–6 s a 10 fps: base 0,01–0,05 con
ráfagas en 0,6–0,9 s (0,10 / 0,17 / 0,17), 1,9–2,6 s (0,09–0,19) y 4,6–5,6 s (0,11–0,17).
#02 0–6 s: subida gradual 1,7–2,9 s (0,07→0,12) sin ningún pico: la cámara **orbita**
alrededor del ingeniero en un entorno 3D, no hay corte entre el plano de serrar y el plano
de pie en la vía.

Consecuencia para la skill: **no se edita con cortes; se coreografía una cámara virtual
continua** dentro de una escena 3D (o 2D con profundidad). El ritmo visual lo dan el vuelo
de la cámara + los cambios de pose del personaje, no el montaje.

## 2. Tabla por video

Cámara estática % = % de intervalos de 0,5 s con desplazamiento global < 0,5 px (a 160 px de
ancho; ≈ < 2 px a 608 px). Despl. medio = desplazamiento global medio por 0,5 s, en px a
160 px de ancho (×3,8 ≈ px a 608 px). Whip = nº de pares a 30 fps con diferencia > 0,20
(picos de movimiento rápido de cámara). Dif. personaje / fondo = cambio medio entre
fotogramas a 2 fps en la zona central vs. franja superior.

| # | Título corto | Dur. | Res. | Cortes duros | Escenas ffmpeg | Whip >0,20 | Cám. estática % | Despl. medio px/0,5 s | Brillo | Sat. | Iluminación dominante | Expresión clave | Movimiento del personaje |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01 | Jarra / dragón | 64,9 s | 608×1080 | 0 | 4 | 0 | 21,4 | 5,2 | 0,565 | 0,404 | Interior palacio cálido (velas, araña, vidriera); atardecer rosa a 32 s; interior de la jarra azul-gris oscuro a 55 s | Inventor neutro → enfadado (cejas anguladas, boca abierta) a 0:04; sudor + **líneas de velocidad** en "run" | Coloca la bola (brazo extendido); poses fijas por plano; cámara push-in al dragón 0,6–0,9 s |
| 02 | Rieles | 65,2 s | 360×640 | 0 | 7 | 0 | 12,6 | 8,5 | 0,624 | 0,471 | Cañón rojo/naranja, sol duro, faro del tren al fondo; luz cálida | Sonrisita → ojos cerrados satisfecho → dientes apretados | Sierra (brazo con chispas); cámara orbita al personaje 2–4 s; desenfoque de movimiento en paisaje ~0:10 |
| 03 | Madogiwa | 60,6 s | 608×1080 | 0 | 2 | 0 | 11,1 | 10,7 | 0,679 | 0,427 | Oficina verde fluorescente, luz fría; puerta con luz cálida | Sonrisa de dientes apretados, ojos cerrados felices; rubor en primer plano extremo a 0:51 | Asoma por la puerta; **rack focus** al botón FIRE en 0:00 (fondo borroso, botón nítido) |
| 04 | Aceite | 64,6 s | 608×1080 | 0 | 2 | 6 | 12,6 | 9,7 | 0,660 | 0,631 | Día, mar azul brillante; noche de tormenta azul oscuro + lluvia a 0:55; estela dorada de aceite | Capitán enfadado (cejas, bigote) agarrando al cocinero impasible (boca plana) | Vierte la olla por la borda; plano cenital inclinado (**dutch**) ~0:32; barco en plano general nocturno |
| 05 | Edison | 39,1 s | 608×1080 | 0 | 2 | 2 | 18,4 | 4,7 | **0,334** | 0,465 | **El más oscuro: una sola bombilla cenital con cono de luz visible, fondo casi negro** | Ojos cerrados → medio cerrados → cejas enfadadas; cara congelada 0–2 s | Sentado con bolas de acero; se levanta (cambio de pose) ~3–4 s; **dolly-out continuo 0–4 s** (cara → cuerpo entero) |
| 06 | Pachinko | 45,1 s | 608×1080 | 0 | 2 | 0 | 12,8 | 4,6 | 0,462 | 0,508 | Fluorescente cálido interior; neón nocturno púrpura/azul exterior | Jugador sonrisita con gafas; empleada ojos cerrados felices | Sentados en fila; cámara avanza por el pasillo en **perspectiva de un punto** (fuga) 0–7 s |
| 07 | Película | 100,5 s | 360×640 | **8 pares >0,30; 61 >0,20** | **160** | 61 | 40,4 | 5,8 | 0,436 | 0,294 | Acción real: cocina cálida, macro de comida con poca profundidad de campo, letterbox con barras difuminadas | Actores reales (no aplica el sistema palito) | Cine real: cortes cada ~0,6 s de media |
| 08 | Campana | 59,6 s | 360×640 | 0 | 2 | 0 | 19,7 | 8,3 | 0,602 | 0,518 | Noche azul/púrpura, luz de luna por la ventana; **corte transversal subterráneo** (capas de tierra, lombriz) a 0:09 | Viuda ojos cerrados serena; muerto neutro en el ataúd | Tumbado en el ataúd; mecedora; push-in lento; plano cenital de la habitación a 0:52 |
| 09 | Montaña rusa | 63,2 s | 608×1080 | 0 | 4 | 0 | 17,1 | 7,6 | 0,565 | 0,481 | Día soleado, cielo azul intenso | Inventor sonrisita burlona (cejas anguladas, dientes) | Señala la pizarra "CIRCULAR LOOP"; **contrapicado** del vagón en el loop ~0:54 |
| 10 | Rosa P-618 | 65,3 s | 360×640 | 0 | 2 | 2 | 19,5 | 6,9 | 0,665 | 0,367 | Paredes rosa saturado; sala común azul-gris fría con rayos de sol; puerta rosa brillante al abrirse | Científico neutro; preso ojos cerrados tranquilo; guardias enfadados | Muestra la carta de color; preso sentado; **puerta que estalla** con escombros rosas ~0:55 |
| 11 | Árbol / sheriff | 59,5 s | 360×640 | 0 | 17 | **8** | 24,8 | 5,4 | 0,512 | 0,275 | Día soleado; noche lluviosa oscura en **POV desde el coche** a 0:50 | Sheriff con **ojos ROJOS brillantes** (único uso de ojos no negros), bigote, furioso | De pie junto a la carretera; **los whip-pans más rápidos del top 20** (máx. dif. 0,299) |
| 12 | Ladrón | 58,4 s | 360×640 | 0 | 2 | 0 | 17,5 | 7,1 | 0,719 | 0,437 | Interior cálido de día; dormitorio noche azul | Gato con ojos grandes amarillo-verdes (**personaje no palito, dibujo completo**); marido preocupado con gafas; mujer feliz | Gato sentado; **plano cenital** de la cama ~0:29 |
| 13 | Cajeros | 57,8 s | 608×1080 | 0 | 2 | 0 | 33,6 | 5,6 | 0,667 | 0,439 | Interior verde/teal fluorescente | Cajero de bigote impasible; cajera dientes apretados, gafas | Over-the-shoulder en caja; **cenital** de fotos de ganadores ~0:49 |
| 14 | Cañones | 63,6 s | 360×640 | 0 | 2 | 1 | 14,5 | 8,7 | 0,631 | 0,465 | Día, mar azul | Pirata ojos apretados por el esfuerzo; soldado de bigote | Esfuerzo con el cañón; disparo con humo; misma gramática que la fórmula, sin protagonista fijo |
| 15 | Duelo | 56,1 s | 608×1080 | 0 | 4 | 9 | 17,4 | 7,8 | 0,586 | 0,470 | Día en desierto; **atardecer naranja a contraluz con flare** ~0:28 | Vaqueros ojos cerrados/sonrisas; telegrafista ojos muy abiertos + dientes | A caballo; **plano general extremo** (personaje ~5 % de la altura del cuadro) en 0:00 |
| 16 | Cómic | 11,4 s | 608×1080 | 0 | 6 | 0 | **81,8** | 3,1 | 0,511 | 0,519 | Viñetas de cómic sobre fondo Minecraft (Nether rojo); bocadillos con texto; marca SWORDSCOMIC.COM | Hombre de cómic dibujado completo (no palito) | Ninguno: paneles estáticos, cambios por fundido |
| 17 | Lanza/escudo | 45,1 s | 608×1080 | 0 | 4 | 0 | 21,6 | 6,6 | 0,624 | 0,440 | Día exterior; fragua naranja cálida; **noche azul en la revelación** (herrero fantasma) | Reyes sonrientes → serios; herrero **fantasma transparente** en la revelación a 0:33 | **Pan lateral simulado 0–4 s** por un tableau de 3 reyes; el menor movimiento medio de la fórmula |
| 18 | Números | 47,1 s | 360×640 | 0 | 4 | 0 | 14,1 | 8,2 | 0,714 | 0,360 | Interior cálido; atardecer por la ventana | **Gota de sudor** + bigote preocupado; sonrisa; ojos muy abiertos + dientes (pánico) a 0:40 | Sostiene el cheque; escribe "8746"; misma gramática que la fórmula |
| 19 | Hwacha | 66,9 s | 608×1080 | 0 | 2 | 0 | 18,2 | 8,9 | 0,535 | 0,398 | Día en muralla; noche lluviosa con faroles ~0:33 | General impasible; soldado preocupado | Acciona la manivela del carro; **contrapicado** de las flechas ~0:57 |
| 20 | Teletransporte | 54,1 s | 608×1080 | 0 | 2 | 1 | 32,4 | 7,4 | 0,567 | 0,348 | Día; noche púrpura en Tokio | Neutro → sonrisa; la copia con bigote y gafas | Entra en la cabina; **pantalla partida horizontal** Tokio/Nueva York ~0:27 |

## 3. Patrones universales (17 videos de la fórmula: 01–06, 08–13, 15, 17–20)

Todos los números son medias sobre los 17, salvo que se diga otra cosa.

### 3.1 Cámara: vuela siempre, nunca corta

- **Cortes duros: 0 en 17/17.** Ningún par de fotogramas consecutivos a 30 fps supera 0,30
  de diferencia (máximos por video: 0,105–0,299).
- **La cámara se mueve en el 80,9 % de los intervalos de 0,5 s** (cámara estática media
  19,1 %; rango 11,1–33,6 %). Solo #16 (81,8 % estática) y #07 (40,4 %) se salen, y no son
  de la fórmula.
- **Desplazamiento global medio: 7,25 px por 0,5 s** a 160 px de ancho ≈ **27 px por 0,5 s
  a 608 px ≈ 55 px/s**. Es una deriva constante, no una cámara fija con sobresaltos.
  Percentil 90 del desplazamiento: 11–22 px por 0,5 s (a 160 px) — los whip-moves.
- **Vocabulario de cámara observado** (sin cortes): push-in lento (02, 0–2 s; 03, 30–51 s),
  dolly-out (05, 0–4 s: cara → cuerpo entero), órbita alrededor del personaje (02, 2–4 s),
  avance en perspectiva de un punto (06, 0–7 s por el pasillo), pan lateral simulado
  (17, 0–4 s), contrapicado (09 loop, 19 hwacha), cenital (12 cama, 13 fotos, 08 habitación),
  dutch/tilt (04 vertido de aceite ~0:32), POV (11 interior del coche ~0:50),
  pantalla partida (20, ~0:27), corte transversal/diagrama (08 tumba, 01 interior de la jarra).
- **Whip-moves como transición:** 0–9 pares por video superan 0,20 de diferencia a 30 fps;
  los más rápidos son #15 (9), #11 (8) y #04 (6). Duran 0,3–1,0 s y sustituyen al corte.

### 3.2 El personaje: dibujo fijo por plano, la cara cambia solo al cambiar de pose

- **Sistema de personaje (17/17):** cabeza redonda blanca, extremidades negras finas
  (palito), ropa plana de color, 1–2 accesorios que identifican el rol (sombrero, corona,
  casco, visera). El gato de #12 y el cómic de #16 son las únicas figuras no-palito.
- **La cara es un dibujo estático dentro de cada plano.** Verificado a 30 fps: en #02 la
  boca es idéntica en 0,77 s, 0,83 s, 0,90 s y 0,97 s mientras la narración sigue; en #05
  la cara es idéntica de 0,00 s a 2,00 s (ojos cerrados, misma boca) mientras la cámara
  hace dolly-out. **No hay lip-sync, no hay parpadeo.**
- **La expresión cambia solo con el cambio de pose/plano.** Repertorio medido en los ~95
  fotogramas vistos (6 estados, nada más): neutro (boca línea pequeña) · sonrisa de dientes
  (rectángulo con dientes) · ojos cerrados felices (∩ ∩) · enfado (cejas anguladas hacia
  abajo) · pánico (ojos grandes + dientes apretados) · ojos rojos brillantes (**solo #11**).
  Accesorios de expresión: gota de sudor (#01, #18), rubor (#03 a 0:51), líneas de velocidad
  radiales (#01 en "run", ~0:05).
- **No hay walk cycle.** Ningún personaje camina con piernas animadas en los fotogramas
  vistos: se desplazan por cambio de pose, por la cámara, o están sentados/de pie. Lo que
  sí se anima: **un brazo en acción** (serrar #02 con chispas, verter #04, accionar la
  manivela #19, apuntar #01) y cambios de pose discretos (sentado → de pie en #05, 3–4 s).
- **Zona del personaje vs. fondo:** la diferencia media entre fotogramas en la zona central
  es 0,140 frente a 0,089 en la franja superior del fondo (ratio 1,6×): el personaje se
  mueve más que el fondo, pero el fondo también se mueve (por la cámara, no por animación
  propia). El fondo es **estático en sí mismo**: lo que se mueve en el fondo son efectos
  (lluvia #04/#11/#19, humo del tren #02, chispas #02, escombros #10), nunca personajes
  secundarios animados de forma continua.

### 3.3 Fondos: ricos y 3D; personaje simple

- **Contraste deliberado:** fondos 3D/cartoon detallados (palacio con vidriera #01, estación
  #02, pasillo de pachinko #06, parque #09, muralla #19) frente a personaje de 5 trazos.
  La paleta dominante es oscura/terrosa en 12/17 (negros y grises #101010–#505050 en el top 3
  de colores), con un color de acento saturado por video: rosa P-618 (#10), azul mar (#04),
  verde oficina (#03), naranja desierto (#02/#15), púrpura noche (#08/#20).
- **Profundidad real:** rack focus (#03, 0:00), desenfoque de fondo en primer plano
  (#01 dragón a 0:01), perspectiva de un punto (#06), capas (personaje / medio / fondo con
  castillo o montaña).
- **Texto dentro del mundo (no es subtítulo):** periódico "THE CLICKETY CLACK LINE!" (#02,
  ~0:32), "PRIZE COUNTER" (#06), "P-618" (#10), "FIRE EMPLOYEE" (#03), "FOR SALE" (#12),
  "TOKYO / NEW YORK" (#20), "CAREER DEVELOPMENT ROOM" (#03, 0:49), letreros "DON'T HIT THE
  TREE" (#11). Siempre en inglés, siempre parte del decorado.

### 3.4 Iluminación: cambia con la escena, no con la revelación

- **Brillo medio 0,593** (rango 0,334–0,719); **saturación media 0,438** (rango 0,275–0,631).
  El más oscuro es #05 (0,334: una bombilla en la oscuridad); los más brillantes son #12
  (0,719) y #18 (0,714), interiores diurnos claros.
- **Desviación del brillo dentro de cada video: 0,089–0,157** (media ~0,12): cada video
  pasa por 2–3 ambientes de luz distintos (día → noche, interior → exterior). Ejemplos:
  #01 palacio cálido → atardecer → interior oscuro de la jarra; #04 día → tormenta nocturna;
  #11 día → noche lluviosa; #17 día → fragua → noche azul.
- **Fuentes de luz visibles y motivadas:** velas y araña (#01), bombilla única con cono
  (#05), faro del tren (#02), luna por la ventana (#08), sol con flare (#15), faroles
  (#19), neón (#06, #11). Sin luz de estudio plana: la luz siempre viene de algo que se ve.
- **La revelación NO tiene tratamiento de luz propio.** En 9/10 revelaciones con "You see"
  el plano es un plano normal de la historia (puerta #03 0:49, mecedora #08 0:52, puerta
  rosa #10 0:52). La única excepción es #17 (ver §5).

### 3.5 Subtítulos: 1–3 palabras, abajo al centro, cambio seco

Medido en 87 observaciones de subtítulo en los fotogramas vistos + detección de píxeles
blancos en la franja inferior (9 videos muestreados):

- **Presencia: 100 % de los fotogramas muestreados** en los 17 de la fórmula y en #07.
  (#16 no tiene subtítulos quemados: el diálogo va en bocadillos.)
- **Posición:** borde superior del texto a ~68 % de la altura del cuadro (rango medido
  66–70 %), centrado horizontalmente. Ocupa la franja ~68–82 % según el tamaño.
- **Tamaño:** altura de mayúscula ~26–42 px a 1080 px de alto (≈ 3 % de la altura).
- **Color:** blanco con contorno negro grueso (~3–4 px a 1080p). Sin fondo, sin sombra
  difuminada, sin color de acento.
- **Palabras a la vez (n = 87): 1 palabra 66 % (57), 2 palabras 32 % (28), 3 palabras 2 % (2).
  Máximo observado: 3 palabras** ("the first coat" #10, "The two kingdoms" #17).
  Incluye números como palabra ("82" en #19, "every 39" en #02).
- **Animación: NINGUNA.** Verificado a 30 fps en #02 (0,70–1,10 s): "gaps" a 0,77 s y 0,83 s
  es idéntico en tamaño y posición; a 0,90 s aparece "into a" **a tamaño completo, sin rampa
  de escala, sin fundido, sin desplazamiento**. El cambio es un salto seco entre 2
  fotogramas. No hay resaltado de la palabra actual (no es karaoke): todo el chunk es blanco.
- **Puntuación incluida:** el chunk lleva el signo que toca ("run.", "feet.", "making soup?",
  "furious,", "steel balls,").

### 3.6 Estructura visual por tramos (dónde va cada cosa)

- **Gancho (0–5 s):** abre en plano medio/general sobre la acción rara o en detalle de
  objeto, **no** en cara: jarra + inventor (#01, 0:00), ingeniero serrando (#02, 0:00),
  botón FIRE en primer plano (#03, 0:00), Edison en dolly-out (#05, 0:00), pasillo de
  pachinko (#06, 0:00), vaquero diminuto en plano general extremo (#15, 0:00). La cámara
  ya se mueve en el segundo 0 (push-in u órbita).
- **Humillación (5–30 s):** primeros planos de cara con la expresión de burla o enfado
  (emperador #01, capitán #04, guardias #10, sheriff de ojos rojos #11) intercalados con
  planos generales del lugar. El primer plano extremo de cara llega aquí, no en el gancho
  (#03 a 0:51, #05 a 0:19, #18 a 0:40).
- **Vuelta con medidas (30–45 s):** planos de objeto/detalle que muestran el número
  (moneda en el hueco #02, olla de aceite #04, carta P-618 #10, fotos de ganadores #13,
  vagón en el loop #09). La cámara baja al detalle.
- **Revelación ("You see", media 74,5 % de la duración; rango 62–88 %, n = 10):**
  03 a 0:49 (81 %), 04 a 0:43 (66 %), 06 a 0:30 (67 %), 08 a 0:53 (88 %), 09 a 0:41 (65 %),
  10 a 0:53 (81 %), 12 a 0:51 (87 %), 13 a 0:44 (75 %), 15 a 0:35 (62 %), 17 a 0:33 (73 %).
  En 4 videos el "You see" es puente al inicio (01 a 0:05, 02 a 0:03, 05 a 0:04, 11 a 0:04)
  y la revelación real no lleva marca verbal. **La revelación no tiene marca visual
  propia** (ver §3.4), salvo #17.
- **Final:** termina en plano general o medio del golpe (jarra con 8 dragones #01,
  tren en el cañón #02, barco en la tormenta #04, puerta rosa reventada #10, hwacha a
  contrapicado #19, cabina de Tokio #20). Corte seco al final, sin fundido ni tarjeta.

## 4. Qué NO hace nunca (17 videos de la fórmula)

1. **Cortes duros: 0.** Ni uno en ~30.000 pares de fotogramas a 30 fps.
2. **Lip-sync: 0.** La boca no se mueve con la narración dentro de ningún plano.
3. **Parpadeo: 0.** Los ojos son un dibujo fijo; el cambio de ojos es cambio de pose.
4. **Walk cycle: 0.** Nadie camina con piernas animadas.
5. **Cámara en mano / shake: 0.** Todos los movimientos son suaves, de cámara virtual.
6. **Zoom brusco (crash zoom): 0.** Los acercamientos son dolly/push-in lentos o whip-moves.
7. **Fundido a negro o disolvencia larga: 0.** Las transiciones son whip-moves de 0,3–1 s.
8. **Texto en pantalla fuera de subtítulos y letreros del mundo: 0.** Sin títulos, sin
   contadores, sin CTA, sin "sígueme", sin tarjeta final.
9. **Subtítulo de más de 3 palabras: 0.** Máximo medido: 3.
10. **Cámara estática más de ~2 s seguidos:** la cámara se mueve en el 80,9 % de los
    intervalos de 0,5 s; el intervalo estático más largo es raro y breve.
11. **Cambio de luz o de paleta para marcar la revelación: 0/10** (salvo #17, que es
    narrativo: el herrero es un fantasma).
12. **Personaje hablando a cámara: 0.** La voz es siempre un narrador externo; ningún
    personaje mueve la boca.
13. **Fondo animado con vida propia: 0.** El fondo es estático; solo hay efectos
    (lluvia, humo, chispas, escombros) y la cámara.
14. **Plano subjetivo prolongado: casi 0.** Solo #11 usa POV (interior del coche, ~0:50)
    y #08 el corte transversal; el resto es tercera persona.
15. **Repetición del mismo encuadre:** cada "plano" es un ángulo nuevo; la cámara no vuelve
    al mismo encuadre dentro de un video (verificado en los 1 fps: ningún frame se repite).

## 5. Las excepciones y la comparación del #17

### 5.1 #07 — clip de película (15,9 M, 100,5 s)

Todo lo contrario de la fórmula: **160 escenas según ffmpeg, 8 pares > 0,30 y 61 pares
> 0,20 a 30 fps** (máx. 0,401) — es cine real con un corte cada ~0,6 s de media. Letterbox
con barras difuminadas (recorte vertical de material horizontal), macro de comida con poca
profundidad de campo, cocina profesional. **Lo único que conserva de la casa: los subtítulos**
(blanco con contorno negro, abajo al centro, 100 % de los fotogramas muestreados, 1 palabra
por chunk: "internal", "again,", "looking"). Cámara estática 40,4 % (la más alta tras #16):
los planos de cine sí se quedan quietos.

### 5.2 #16 — cómic (9,7 M, 11,4 s)

Viñetas estáticas centradas sobre fondo 3D tipo Minecraft (Nether rojo). **Cámara estática
81,8 %**; desplazamiento medio 3,1 px/0,5 s (el más bajo de los 20). Cambios de viñeta por
fundido, 0 cortes duros (máx. dif. 0,174). Sin subtítulos quemados: el diálogo va en
**bocadillos** ("COULD IT BE?", "THE SWORD OF LIES?", "WELL I'M CONVINCED!", "I DON'T...").
Marca de agua "SWORDSCOMIC.COM" bajo la viñeta. El fondo 3D se mueve muy despacio detrás
de la viñeta (parallax leve).

### 5.3 #14 — lista (10,0 M, 64 s)

Visualmente **es de la fórmula** (0 cortes duros, máx. dif. 0,202, cámara estática 14,5 %,
desplazamiento 8,7 px/0,5 s, subtítulos 1 palabra por chunk). La diferencia es solo
narrativa (escalada sin protagonista fijo ni humillación) y de puesta en escena: cada
nivel de munición es un escenario distinto (cubierta pirata → barco disparando → cañón
Rodman con bandera de EE. UU.), como si fueran 5 mini-historias encadenadas por la misma
cámara volante.

### 5.4 #17 lanza/escudo vs. el resto de la fórmula

| Aspecto | #17 (45,1 s) | Resto de la fórmula (media 17) |
|---|---|---|
| Cortes duros | 0 | 0 |
| Cámara estática % | 21,6 | 19,1 |
| Desplazamiento medio | 6,6 px/0,5 s | 7,25 px/0,5 s |
| Diferencia media entre fotogramas | **0,096 (la más baja)** | 0,115–0,143 |
| "You see" | 0:33 (73 %) | 62–88 % (media 74,5 %) |
| Subtítulos | 1–3 palabras, igual estilo | 1–3 palabras |
| **Fondos** | **Más planos / ilustrados 2D** (montañas y castillos pintados, degradados suaves) | Entornos 3D renderizados con textura y volumen |
| **Apertura** | **Pan lateral simulado 0–4 s**: un tableau ancho con los 3 reyes; la cámara reencuadra de izquierda a derecha revelando a cada rey (el herrero cambia de pose entre reencuadres: sonríe → serio → apunta) | Vuelo 3D con push-in/órbita desde el segundo 0 |
| **Revelación** | **Única marca visual de revelación del top 20**: el herrero aparece como **fantasma transparente** con contorno luminoso, entre los dos reyes, con el escudo partido (lanza roja / escudo teal) arriba y paleta nocturna azul | Sin marca visual (plano normal de la historia) |
| Composición | Simétrica y emblemática: rojo vs. teal, dos reyes enfrentados, herrero mediador en el centro; círculo rojo/teal en el suelo | Narrativa con profundidad (personaje / medio / fondo) |

Conclusión: #17 **sí es de la fórmula** en gramática (0 cortes, cámara volante, subtítulos,
"You see" al 73 %), pero es el más "ilustrado" y el más quieto: el menor movimiento medio
de los 17 y la única revelación con efecto visual propio — y ese efecto es narrativo
(el herrero está muerto), no una regla de estilo.

## 6. Ejemplos con timestamp exacto

- **01, 0:00–0:01** — plano medio del inventor poniendo la bola; a 0:01 push-in rápido al
  dragón en primer plano extremo (fondo desenfocado, escamas doradas nítidas). Subtítulo:
  "bronze" → "a dragon's".
- **01, ~0:05** — inventor con **líneas de velocidad radiales** blancas, gota de sudor,
  brazo señalando: el momento "run!". Único uso de speed lines en el top 20.
- **02, 0:00–2:00** — mismo plano continuo: push-in lento mientras sierra (chispas en el
  punto de corte); a ~2 s la cámara orbita y el ingeniero queda de frente, ojos cerrados.
  Subtítulos: "He sawed" → "into a" → "every 39" (cambio seco a 0,83→0,90 s, sin pop).
- **02, ~0:10** — plano de paisaje con **desenfoque de movimiento** fuerte (cámara rápida).
- **03, 0:00** — rack focus: botón "FIRE EMPLOYEE" nítido en primer plano, personaje
  borroso detrás, mazo entrando por la derecha.
- **03, 0:49** — revelación: puerta "CAREER DEVELOPMENT ROOM", plano fijo, sin marca visual.
  Subtítulo: "went."
- **04, ~0:32** — plano cenital inclinado (dutch) del cocinero vertiendo la olla por la borda.
- **04, ~0:55** — plano general nocturno: barco en tormenta, lluvia en rayas blancas,
  estela dorada de aceite detrás.
- **05, 0:00–4:00** — **dolly-out continuo**: cara en primer plano (ojos cerrados, cara
  congelada) → cuerpo entero en la silla con bolas de acero y platos; a ~3–4 s el personaje
  se levanta (cambio de pose) y abre los ojos. Brillo medio del video: 0,334.
- **06, 0:00–0:07** — avance por el pasillo de pachinko en perspectiva de un punto: dos
  filas de máquinas y taburetes rojos fugando al fondo, personajes sentados en fila.
- **08, 0:09** — corte transversal subterráneo: ataúd, cuerda de la campana subiendo por
  las capas de tierra (hierba, tierra con piedras, lombriz), cielo azul arriba.
- **10, ~0:55** — la puerta rosa estalla: escombros rosas volando, preso en el vano con
  los brazos en alto, guardias en primer plano.
- **11, ~0:29** — primer plano del sheriff: **ojos rojos brillantes**, bigote, cartel
  "DON'T HIT THE TREE" con flecha de neón detrás, rayas de velocidad en los bordes.
- **11, ~0:50** — POV desde el interior del coche: volante, salpicadero, carretera
  lluviosa de noche, árbol con el cartel luminoso.
- **12, ~0:29** — plano cenital de la cama: matrimonio (él con gafas, preocupado; ella
  feliz estirándose), papel pintado azul nocturno.
- **15, 0:00** — plano general extremo: el vaquero mide ~5 % de la altura del cuadro en
  medio de la calle polvorienta del pueblo.
- **17, 0:00–0:04** — pan lateral simulado: rey rojo (lanza) → herrero (sonríe, bolsas de
  dinero) → rey teal (escudo); el herrero cambia de expresión entre reencuadres.
- **17, 0:33** — revelación: herrero **fantasma transparente** entre los dos reyes,
  escudo partido rojo/teal arriba, paleta nocturna azul. Subtítulo: "You see".
- **20, ~0:27** — **pantalla partida horizontal**: arriba Tokio de noche (púrpura, torre,
  cerezo, cabina "ARRIVED") y abajo Nueva York de día (cabina "SENT"); subtítulo "Now"
  centrado en la mitad inferior.

## 7. Ficha técnica resumida para reproducir el estilo (lo medido, no lo opinado)

- **Formato:** vertical 9:16, 608×1080, 30 fps, AV1 (12/20) o 360×640 h264 (8/20).
- **Duración fórmula:** 39–67 s (media 57,6 s).
- **Montaje:** 0 cortes duros. Una cámara virtual continua por video (o 2–7 tramos unidos
  por whip-moves de 0,3–1,0 s). La cámara se mueve en ~81 % del tiempo; deriva media
  ~55 px/s a 608 px de ancho.
- **Personaje:** palito (cabeza redonda blanca, miembros negros finos, ropa plana de color).
  Cara de 6 estados, estática dentro del plano; cambia solo con la pose. Sin lip-sync, sin
  parpadeo, sin walk cycle. Un brazo anima la acción; el resto del cuerpo es pose.
- **Fondo:** 3D/cartoon rico y detallado, estático en sí mismo; profundidad por rack focus,
  DOF, perspectiva y capas. Un color de acento saturado por video. Texto solo dentro del
  mundo (letreros, periódicos).
- **Luz:** motivada y visible (velas, bombilla, sol, luna, neón); 2–3 ambientes por video;
  brillo medio 0,59, saturación media 0,44. La revelación no cambia la luz.
- **Subtítulos:** blanco, negrita, contorno negro, abajo al centro (borde superior ~68 % de
  la altura), altura ~3 % del cuadro, 1–3 palabras por chunk (66 % / 32 % / 2 %), cambio
  seco sin animación, presentes el 100 % del tiempo (salvo #16, que usa bocadillos).
- **Revelación:** "You see" al 62–88 % (media 74,5 %); sin marca visual, salvo efecto
  narrativo puntual (#17 fantasma).
- **Efectos (uso puntual, 1–2 por video):** líneas de velocidad, gota de sudor, rubor, ojos
  rojos, lluvia, humo, chispas, escombros, fantasma transparente, desenfoque de movimiento
  en whip-moves, flare de sol.
- **Planos especiales (1 por video como mucho):** POV (#11), pantalla partida (#20), corte
  transversal (#08), cenital (#12/#13), contrapicado (#09/#19), dutch (#04), rack focus (#03).

## 8. Archivos

- Informe: `~/workspace/ricks-clips-skill/analisis-visual/ANALISIS_VISUAL_FOTOGRAMA.md` (este archivo)
- Métricas: `~/workspace/ricks-clips-skill/analisis-visual/metrics.json`
- Script de medición: `~/workspace/ricks-clips-skill/analisis-visual/medir.py`
- Frames: `~/workspace/ricks-clips-skill/analisis-visual/frames/<NN>/` (1.883 jpgs: 1 fps + 4 fps
  en primeros 5 s y en la revelación)
- Informe narrativo previo: `~/workspace/ricks-clips-3000/ANALISIS_RicksClips3000.md`
