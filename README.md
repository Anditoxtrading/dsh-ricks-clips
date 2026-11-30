# dsh-ricks-clips

DeepSeek Harness plugin that bundles the **Ricks Clips storytime-3D skill**:
generate vertical storytime animations in the style of [@RicksClips3000](https://www.youtube.com/@RicksClips3000)
— a stickman character living in a real 3D world, one continuous flying
camera with zero hard cuts, cell-shaded lighting, word-by-word subtitles —
with **Blender + ffmpeg**, from script to final MP4. No AI video generator,
no paid API.

## Install

```sh
dsh plugin --profile web add -w "github:Anditoxtrading/dsh-ricks-clips#main"
```

Then restart DeepSeek Harness. The skill appears on the Plugins page and
`/ricks-clips` appears in the command palette. (For the desktop app, repeat
with `--profile desktop`. Pin a commit instead of `#main` when you want the
same code back next month.)

## What the agent gets

- **The skill** (`skills/ricks-clips/SKILL.md`, 601 lines): the 6-step
  narrative formula, the measured visual specification, the Bookshelf
  method, the 10-step workflow, quick-reference numbers and the checklist.
  Built from a frame-by-frame measured analysis of the 20 most-viewed
  Ricks Clips Shorts (1,883 frames, ~30,000 consecutive frame pairs:
  **0 hard cuts**, camera moving 80.9% of the time) plus a full
  transcription of the Bookshelf reference video
  ("How to GENUINELY make Rick Clips Quality Videos with only Claude").
- **References** (`skills/ricks-clips/references/`): the narrative
  analysis, the frame-by-frame visual analysis, the Bookshelf report,
  the technical specification and the measured `metrics-visual.json`.
- **Templates**: brief, script and `scene-plan.schema.json`.
- **Code starter** (`skills/ricks-clips/code/starter/`): three.js skeleton
  (rig, face, world, lighting, camera, subtitles, render) + QA script.
- **Blender pipeline** (`scripts/`): the working `blender_minimo.py`
  (classroom + freezer, real armature skeleton, analytic IK feet,
  cell-shaded head, multi-frame face transitions, motivated lighting,
  continuous camera, `--preview` mode) and `ensamblar_demo.py`
  (style-1 subtitles + ffmpeg assembly + automatic QA).
- **Example**: the tree/instinct story (`examples/arbol-instinto/`).

When the skill loads, the plugin appends a `## Runtime` section with the
absolute paths of the scripts and the exact commands (preview → full
render → assemble), so the model never has to guess them.

## Requirements (on the machine that renders)

- Blender 4.2+ and ffmpeg on PATH (or set them in the plugin config).
- Python 3 for the assembly script.
- A voice: the skill expects a single narrator voice with real
  word timings (`words.json`). Voice generation itself is not bundled;
  use your own TTS or recording.

## Honest limits

- The three.js starter is a **skeleton, not a finished engine**:
  `render.js` fails until `drawCharacterFrame` (the 2D drawing) is
  implemented. That is part of the job, not a prior failure.
- The Blender scripts ship with the Mpemba demo story baked in. The
  agent adapts them per story following the skill; they are not a
  generic one-click renderer.
- Eevee software rendering without a GPU is slow: **~55 s/frame
  measured at 608×1080 on a CPU-only VM**. Use a GPU machine for full
  renders (450 frames ≈ 15 s of video).
- The paid Bookshelf skill ($9 / $9.99) was **not** bought and is **not**
  included. The skill reconstructs the style from measurements; it does
  not reveal the channel's real production workflow.
- DeepSeek Harness is a developer preview and warns of
  compatibility-breaking changes. This plugin targets the 0.2.x
  release-candidate line; if a peer export is renamed, the Harness will
  say so at install time.

## Configuration

Defaults work with zero configuration. Override in your profile's
`cordis.patch.yml`:

```yaml
- id: ricks-clips
  config:
    blender: /usr/local/bin/blender
    python: python3
    ffmpeg: ffmpeg
    mode: FIEL
```

`mode` is `FIEL` (Ricks as measured, default) or `MEJORADO` (Bookshelf
method: per-frame faces, full 3D skeleton, reactive world). A MEJORADO
video must never be presented as "exactly like Ricks".

## Development

```sh
npm run check   # node --check lib/index.js
npm test        # stubbed-peer test, no Harness needed
```

`npm test` copies tiny stubs of `@deepseek-ai/dsh-skill` and
`@deepseek-ai/schemastery` into `node_modules` for the run, imports
`lib/index.js`, calls `apply()` with a fake skill registry and asserts
the provider lists and resolves the skill with its Runtime section.

## License

MIT — see [LICENSE](LICENSE).
