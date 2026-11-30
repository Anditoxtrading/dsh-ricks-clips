// world.js — Mundo construido por código, parte por parte.
// [BOOKSHELF] Nada descargado ni pegado. Cada objeto es una función
// con sus partes móviles. El mundo reacciona: cada reacción es un evento
// con timestamp en scene-plan.json y PERMANECE después de aparecer.

export function buildWorld(scene, opts = {}) {
  const world = {
    terrain: terrain(16000, 16000, 'wheatStrips'),
    road: road({ len: 2000, lanes: 2, shoulders: true }),
    guardrails: guardrails({ dents: [] }), // dents: [] al inicio
    grass: grass({ blades: 90000 }),
    sky: sky({ clouds: true, sun: true, moon: true }),
    objects: [],
  };
  // Objetos de la escena: cada uno con sus partes. Añadir aquí los del
  // plan (PickupBody, CutoffSaw, makeSign, makeThermos, ...).
  for (const make of opts.objects ?? []) world.objects.push(make(scene));
  return world;
}

function terrain(w, d, pattern) { return { type: 'terrain', w, d, pattern }; }
function road({ len, lanes, shoulders }) { return { type: 'road', len, lanes, shoulders, cracks: true, stones: true }; }
function guardrails({ dents }) { return { type: 'guardrails', dents }; } // dent = { t0, pos, depth }
function grass({ blades }) { return { type: 'grass', blades }; }
function sky({ clouds, sun, moon }) { return { type: 'sky', clouds, sun, moon }; }

// Puerta que se abre y revela interior real (asientos, pedales,
// tablero, paneles gruesos). open01: 0 cerrada, 1 abierta.
export function carDoor(state = { open01: 0 }) { return { type: 'carDoor', ...state }; }
// Hoja de sierra: gira (spin01: 0-1 por vuelta) y corta (cutting: bool).
export function cutoffSaw(state = { spinning: false, cutting: false }) { return { type: 'cutoffSaw', ...state }; }
// Guardarraíl que se dobla al chocar: añadir una abolladura con t0.
export function bendGuardrail(world, dent) { world.guardrails.dents.push(dent); return world; }
// Surco real al cortar: aparece con t0 y permanece.
export function addGroove(world, groove) { (world.grooves ??= []).push(groove); return world; }
