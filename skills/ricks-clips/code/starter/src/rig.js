// rig.js — Esqueleto 3D del personaje palito.
// [BOOKSHELF] joints obligatorios: caderas, pecho, cabeza, rodillas,
// codos, manos, pies. El dibujo 2D se construye ENCIMA de estas
// posiciones en cada fotograma (MEJORADO) o en cada pose (FIEL).
// Regla dura: los pies quedan plantados donde pisan, sin deslizar.

export const JOINTS = [
  'caderas', 'pecho', 'cabeza',
  'rodilla_izq', 'rodilla_der', 'codo_izq', 'codo_der',
  'mano_izq', 'mano_der', 'pie_izq', 'pie_der',
];

// Pose: ángulos de flexión en grados. Rango anatómico: rodilla 0-140,
// codo 0-145. Nunca hiperextensión (ángulo negativo).
export function checkPose(pose) {
  const errors = [];
  for (const [joint, deg] of Object.entries(pose)) {
    if (joint.startsWith('rodilla') && (deg < 0 || deg > 140)) {
      errors.push(`${joint}=${deg} fuera de 0-140`);
    }
    if (joint.startsWith('codo') && (deg < 0 || deg > 145)) {
      errors.push(`${joint}=${deg} fuera de 0-145`);
    }
  }
  return errors;
}

// Poses discretas del modo FIEL. Cada pose es un diccionario
// joint -> ángulo, más la posición de las caderas (x, y, z).
// El render interpola SOLO entre poses dentro de un plano en MEJORADO;
// en FIEL el personaje adopta la pose y se queda en ella.
export const POSES = {
  de_pie: { caderas: [0, 1.0, 0], rodilla_izq: 5, rodilla_der: 5, codo_izq: 10, codo_der: 10 },
  sentado_coche: { caderas: [0, 0.55, 0], rodilla_izq: 90, rodilla_der: 90, codo_izq: 70, codo_der: 70 },
  de_rodillas_cortando: { caderas: [0, 0.45, 0], rodilla_izq: 90, rodilla_der: 10, codo_izq: 60, codo_der: 30 },
  senalando: { caderas: [0, 1.0, 0], rodilla_izq: 5, rodilla_der: 5, codo_izq: 10, codo_der: 5 },
  serrando: { caderas: [0, 1.0, 0], rodilla_izq: 15, rodilla_der: 10, codo_izq: 45, codo_der: 45 },
};

// Comprueba que el pie de apoyo no se desliza entre dos fotogramas:
// distancia recorrida (en px a 608 de ancho) debe ser <= 2.
export function checkPlantedFoot(prevPos, nextPos, pxPerUnit) {
  const dx = (nextPos[0] - prevPos[0]) * pxPerUnit;
  const dz = (nextPos[2] - prevPos[2]) * pxPerUnit;
  return Math.hypot(dx, dz) <= 2;
}
