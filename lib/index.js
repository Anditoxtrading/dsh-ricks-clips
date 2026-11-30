/**
 * dsh-ricks-clips — DeepSeek Harness bundle plugin.
 *
 * Registers ONE skill provider and nothing else (the smallest useful
 * plugin, same shape as @gyanpark/dsh-image-notes): the bundled
 * "ricks-clips" skill, a 601-line production skill built from a
 * frame-by-frame measured analysis of the 20 most-viewed Ricks Clips
 * Shorts (1,883 frames, 0 hard cuts) plus a full transcription of the
 * Bookshelf reference video. The agent loads it on demand (`/ricks-clips`
 * in the command palette, or on its own when the user asks for a
 * Ricks Clips style video) and follows it to generate the animation
 * with Blender + ffmpeg — no AI video generator, no paid API.
 *
 * Plain JavaScript, no build step: `lib/index.js` is committed as-is,
 * so a `dsh plugin add github:...` install needs no `prepare` script
 * and no build allowance.
 */
import { readFile } from 'node:fs/promises'
import { fileURLToPath } from 'node:url'
import path from 'node:path'
import z from '@deepseek-ai/schemastery'
import { BUNDLED_SKILL_RANK } from '@deepseek-ai/dsh-skill'

export const name = 'dsh-ricks-clips'

export const inject = ['skills']

export const Config = z.object({
  blender: z.string().default('blender').description('Blender executable used for renders.'),
  python: z.string().default('python3').description('Python executable for the assembly script.'),
  ffmpeg: z.string().default('ffmpeg').description('ffmpeg executable for assembly.'),
  mode: z.string().default('FIEL').description('Default Ricks mode: FIEL (Ricks as measured) or MEJORADO (Bookshelf method).'),
})

const SKILL_PATH = fileURLToPath(new URL('../skills/ricks-clips/SKILL.md', import.meta.url))
const SCRIPTS_DIR = fileURLToPath(new URL('../scripts/', import.meta.url))

/** Minimal YAML frontmatter parser (no dependency): returns { data, content }. */
export function parseFrontmatter(raw) {
  const m = raw.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n?([\s\S]*)$/)
  if (!m) return { data: {}, content: raw }
  const data = {}
  for (const line of m[1].split(/\r?\n/)) {
    const kv = line.match(/^([A-Za-z0-9_-]+):\s*(.*)$/)
    if (kv) data[kv[1]] = kv[2].trim()
  }
  return { data, content: m[2] }
}

function runtimeSection(config) {
  const blender = config?.blender || 'blender'
  const python = config?.python || 'python3'
  const ffmpeg = config?.ffmpeg || 'ffmpeg'
  const mode = config?.mode || 'FIEL'
  return `
## Runtime (dsh-ricks-clips)

This skill runs inside DeepSeek Harness with this plugin installed.
Use these exact paths and commands; do not guess them.

- Skill directory: ${path.dirname(SKILL_PATH)}
- Blender pipeline script: ${path.join(SCRIPTS_DIR, 'blender_minimo.py')}
- Assembly script (subtitles + ffmpeg + QA): ${path.join(SCRIPTS_DIR, 'ensamblar_demo.py')}
- Blender executable: ${blender}
- Python executable: ${python}
- ffmpeg executable: ${ffmpeg}
- Default mode: ${mode}

Commands (run from the video project directory, which must contain
words.json with the real voice word timings):

- Preview, 1 frame per shot, verify lighting before the full render:
  \`${blender} -b --python ${path.join(SCRIPTS_DIR, 'blender_minimo.py')} -- --preview\`
- Full render (608x1080, 30 fps, Eevee):
  \`${blender} -b --python ${path.join(SCRIPTS_DIR, 'blender_minimo.py')}\`
- Assemble (subtitles style 1 + ${ffmpeg} + automatic QA):
  \`${python} ${path.join(SCRIPTS_DIR, 'ensamblar_demo.py')} voz.wav\`

Honest limits, do not work around them silently:

- The three.js starter in skills/ricks-clips/code/starter/ is a SKELETON:
  render.js fails until drawCharacterFrame (the 2D drawing) is implemented.
  That is part of the job, not a prior failure.
- The Blender scripts ship with the Mpemba demo story baked in (classroom +
  freezer, Erasto vs rival). Adapt them per story following this skill;
  do not present the Mpemba story as a new video.
- Eevee software rendering without a GPU is slow: ~55 s/frame measured at
  608x1080 on a CPU-only VM. Use a GPU machine for full renders.
- No AI video generator (Flow, Veo, Kling, Sora) and no paid API is used
  anywhere in this pipeline. The paid Bookshelf skill is NOT included.
`
}

export async function apply(ctx, config = {}) {
  // Read only the front matter at startup; the full file loads lazily in get().
  const rawHead = await readFile(SKILL_PATH, { encoding: 'utf8' })
  const { data } = parseFrontmatter(rawHead)
  const description = data.description || 'Generate Ricks Clips style storytime 3D videos with Blender + ffmpeg.'

  const candidate = {
    name: 'ricks-clips',
    description,
    invocation: { modelInvocable: true, userInvocable: true },
    source: 'bundled',
    rank: BUNDLED_SKILL_RANK,
    locator: SKILL_PATH,
  }

  const provider = {
    name: 'dsh-ricks-clips',
    list: () => Promise.resolve([candidate]),
    async get(cand, options) {
      const raw = await readFile(cand.locator, { encoding: 'utf8', signal: options?.signal })
      const { content } = parseFrontmatter(raw)
      return {
        name: cand.name,
        description: cand.description,
        content: content + runtimeSection(config),
      }
    },
  }

  ctx.skills.registerProvider(() => provider)
}
