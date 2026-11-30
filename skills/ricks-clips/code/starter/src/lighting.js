// lighting.js — Un sol real.
// [BOOKSHELF] Todo recibe su luz del sol. Sombras reales en el suelo,
// sombras de nube suaves a la deriva, ciclo día -> atardecer -> noche.
// Regla: de noche las caras siguen blancas y limpias, nunca gris fangoso.

// Sol: azimuth/elevación en grados + hora del día. La elevación baja
// al atardecer y es negativa de noche (entonces mandan los faros).
export function sunPosition(timeOfDay) {
  const table = {
    dia: { azimuth: 210, elevation: 45 },
    atardecer: { azimuth: 260, elevation: 8 },
    noche: { azimuth: 300, elevation: -10 },
  };
  return table[timeOfDay] ?? table.dia;
}

// Sombreado facial desde la posición real del sol: devuelve el lado
// sombreado ('izq' | 'der') y la intensidad 0..1. En FIEL se calcula
// una vez por pose; en MEJORADO, en cada fotograma.
export function faceShading(sun, characterFacingDeg = 0) {
  const rel = ((sun.azimuth - characterFacingDeg) % 360 + 360) % 360;
  const side = rel < 180 ? 'der' : 'izq';
  const intensity = Math.min(1, Math.abs(Math.sin((rel * Math.PI) / 180)) * 0.8 + 0.2);
  return { side, intensity, highlight: true }; // highlight fino en el borde
}

// Sombra de nube: mancha suave que se desplaza por los campos.
// drift: px/s a 608 de ancho, dirección en grados.
export function cloudShadow(t, { drift = 5, direction = 90 } = {}) {
  const rad = (direction * Math.PI) / 180;
  return { x: Math.cos(rad) * drift * t, y: Math.sin(rad) * drift * t, soft: true };
}
