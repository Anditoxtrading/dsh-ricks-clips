// face.js — Cara del personaje.
// FIEL [RICKS-MEDIDO]: 6 estados, estática dentro de cada plano.
// MEJORADO [BOOKSHELF]: mezcla continua, cejas primero, ojos en parpadeo.

export const FACE_STATES = [
  'neutral', 'sonrisa_dientes', 'ojos_cerrados_feliz',
  'enfado', 'panico', 'ojos_rojos', // ojos_rojos: solo si el plan lo justifica
];

// Dibujo de cada estado: ojos, cejas, boca. La cara es blanca pura;
// el sombreado (cell shading en un lado + highlight en el borde) se
// calcula desde la posición del sol, no se pinta fijo (ver lighting.js).
export const FACE_DRAWING = {
  neutral: { ojos: 'puntos', cejas: 'rectas', boca: 'linea_pequena' },
  sonrisa_dientes: { ojos: 'puntos', cejas: 'rectas', boca: 'rectangulo_dientes' },
  ojos_cerrados_feliz: { ojos: 'arcos_cerrados', cejas: 'rectas', boca: 'sonrisa' },
  enfado: { ojos: 'puntos', cejas: 'anguladas_abajo', boca: 'linea_recta' },
  panico: { ojos: 'grandes', cejas: 'levantadas', boca: 'dientes_apretados' },
  ojos_rojos: { ojos: 'rojos_brillantes', cejas: 'anguladas_abajo', boca: 'linea_recta' },
};

// MEJORADO: mezcla de emociones. blend = { sorprendido: 0.6, preocupado: 0.4 }.
// Devuelve los parámetros interpolados; el llamador los dibuja.
// La transición entre dos mezclas dura varios fotogramas (ver
// transitionFrames) y sigue el orden: cejas primero, boca después.
export function blendFaces(from, to, t) {
  // t: 0..1 a lo largo de la transición. Interpolación lineal por canal;
  // el orden cejas->boca lo aplica el render (primero actualiza cejas
  // durante la primera mitad, luego la boca).
  const out = {};
  for (const key of Object.keys({ ...from, ...to })) {
    out[key] = (from[key] ?? 0) + ((to[key] ?? 0) - (from[key] ?? 0)) * t;
  }
  return out;
}

// Un cambio de forma de ojos se esconde dentro de un parpadeo:
// el fotograma del parpadeo (ojos cerrados) es el único en el que la
// forma de los ojos puede cambiar. Devuelve true si el fotograma f
// es un fotograma de parpadeo dentro de la transición.
export function isBlinkFrame(f, blinkStart, blinkLength = 3) {
  return f >= blinkStart && f < blinkStart + blinkLength;
}
