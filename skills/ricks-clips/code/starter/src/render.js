// render.js — Orquestador del render por fotogramas.
// Flujo: scene-plan.json -> por cada fotograma a 30 fps: sol, personaje
// (pose/emoción de ese instante), mundo (eventos activos), cámara ->
// fotograma PNG -> ffmpeg une PNGs + voz + SFX + música en MP4.
// ESQUELETO: implementa el bucle y las comprobaciones; el dibujado 2D
// sobre three.js (drawCharacterFrame) es el trabajo que la IA
// programadora debe completar siguiendo SKILL.md §4 y
// references/04-especificacion-tecnica.md. No finjas que renderiza
// si drawCharacterFrame no está implementado: falla con error claro.

import { readFileSync, mkdirSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { checkPose } from './rig.js';
import { FACE_DRAWING } from './face.js';
import { buildWorld } from './world.js';
import { CameraDirector } from './camera.js';
import { chunkWords } from './subtitles.js';

const FPS = 30;

function parseArgs() {
  const args = Object.fromEntries(
    process.argv.slice(2).map((a) => {
      const [k, v] = a.split('=');
      return [k.replace(/^--/, ''), v];
    }),
  );
  return args;
}

export function drawCharacterFrame() {
  // TODO (implementar): dibujar el personaje 2D sobre el rig 3D para
  // este fotograma, con sombreado desde el sol y cara del estado actual.
  throw new Error(
    'drawCharacterFrame no implementado: completa el dibujado 2D ' +
    'siguiendo SKILL.md §4.2-4.5 antes de renderizar.',
  );
}

function main() {
  const { plan: planPath, out = './out' } = parseArgs();
  if (!planPath) throw new Error('Uso: node src/render.js --plan=scene-plan.json --out=./out');
  const plan = JSON.parse(readFileSync(planPath, 'utf8'));

  // Puertas previas al render: poses válidas y caras conocidas.
  for (const scene of plan.scenes) {
    const errs = checkPose(scene.character.pose_angles ?? {});
    if (errs.length) throw new Error(`Escena ${scene.id}: pose inválida: ${errs.join('; ')}`);
    if (!FACE_DRAWING[scene.character.emotion]) {
      throw new Error(`Escena ${scene.id}: emoción desconocida: ${scene.character.emotion}`);
    }
  }

  const words = JSON.parse(readFileSync(plan.voice.words_file, 'utf8'));
  const subtitleChunks = chunkWords(words);
  const bad = subtitleChunks.filter((c) => c.words > 3);
  if (bad.length) throw new Error(`Subtítulos con más de 3 palabras: ${JSON.stringify(bad.slice(0, 3))}`);

  const duration = Math.max(...plan.scenes.map((s) => s.t1));
  const totalFrames = Math.round(duration * FPS);
  mkdirSync(`${out}/frames`, { recursive: true });

  // El mundo se construye una vez y se guarda para reutilizarlo
  // ("save that model" [BOOKSHELF]).
  const world = buildWorld(null, { objects: [] });
  const camera = new CameraDirector(
    plan.scenes.map((s) => ({ t: s.t0, pos: [0, 1.6, 6], target: [0, 1, 0], fov: 50 })),
  );
  void world; void camera;

  // Bucle de fotogramas: aquí iría la captura real (puppeteer +
  // three.js en Chromium headless, o headless-gl). Este esqueleto
  // NO renderiza todavía: falla con un error claro en vez de
  // producir un video vacío. Completa drawCharacterFrame() y quita
  // este throw para activar el render.
  throw new Error(
    'Render incompleto: drawCharacterFrame() es un esqueleto. ' +
    'Complétalo siguiendo SKILL.md §4 y references/04-especificacion-tecnica.md, ' +
    'luego quita este throw.',
  );
  for (let f = 0; f < totalFrames; f++) {
    const t = f / FPS;
    void t;
    // drawCharacterFrame(t, plan, world, camera);
  }

  // Ensamblaje con ffmpeg (voz + SFX + música por debajo de la voz).
  // Se ejecuta solo cuando los fotogramas existen de verdad.
  execFileSync('ffmpeg', [
    '-y', '-framerate', String(FPS), '-i', `${out}/frames/frame_%06d.png`,
    '-i', plan.voice.file,
    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-c:a', 'aac',
    `${out}/video_FINAL.mp4`,
  ], { stdio: 'inherit' });
  console.log(`OK: ${totalFrames} fotogramas, ${duration.toFixed(2)} s -> ${out}/video_FINAL.mp4`);
}

if (import.meta.url === `file://${process.argv[1]}`) main();
