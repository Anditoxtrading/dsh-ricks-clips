// camera.js — Una sola cámara virtual continua, sin cortes.
// [RICKS-MEDIDO] 0 cortes duros; deriva media ~55 px/s a 608 px;
// la cámara se mueve en ~81% del tiempo; whip-moves de 0,3-1,0 s como
// única transición. [BOOKSHELF] zoom suave al objeto que la voz
// menciona y ease de vuelta; sin saltos bruscos.

export class CameraDirector {
  constructor(keyframes) {
    // keyframes: [{ t, pos: [x,y,z], target: [x,y,z], fov }]
    this.keyframes = [...keyframes].sort((a, b) => a.t - b.t);
  }

  // Posición en el instante t (s), con easing suave entre keyframes.
  // Nunca un salto: la interpolación es continua por construcción.
  at(t) {
    const k = this.keyframes;
    if (t <= k[0].t) return k[0];
    if (t >= k[k.length - 1].t) return k[k.length - 1];
    for (let i = 0; i < k.length - 1; i++) {
      if (t >= k[i].t && t <= k[i + 1].t) {
        const u = (t - k[i].t) / (k[i + 1].t - k[i].t);
        const e = u * u * (3 - 2 * u); // smoothstep
        return {
          t,
          pos: lerp3(k[i].pos, k[i + 1].pos, e),
          target: lerp3(k[i].target, k[i + 1].target, e),
          fov: k[i].fov + (k[i + 1].fov - k[i].fov) * e,
        };
      }
    }
    return k[k.length - 1];
  }

  // Whip-move: aceleración breve entre dos encuadres (0,3-1,0 s).
  // La velocidad sube gradualmente durante 3-10 fotogramas, nunca en uno.
  // Se modela como un keyframe intermedio con easing más pronunciado.
  static whip(from, to, durationS = 0.6) {
    if (durationS < 0.3 || durationS > 1.0) {
      throw new Error(`whip-move de ${durationS}s: debe durar 0,3-1,0 s`);
    }
    return { from, to, durationS, kind: 'whip-move' };
  }
}

function lerp3(a, b, t) { return a.map((v, i) => v + (b[i] - v) * t); }

// Deriva de referencia: 55 px/s a 608 px de ancho. Si la cámara se
// mueve menos del 70% del tiempo, el video se siente parado (ver QA).
export const REFERENCE_DRIFT_PX_PER_S = 55;
export const MIN_MOVING_FRACTION = 0.7; // referencia medida: 0,809
