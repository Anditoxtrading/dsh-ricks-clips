import { strict as assert } from 'node:assert'
import { test } from 'node:test'
import { cpSync, existsSync, readFileSync } from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..')

// Test without the Harness: copy the tiny peer stubs into node_modules for
// the duration of the run (same approach as @gyanpark/dsh-image-notes).
// Stubs live in test/stubs/@deepseek-ai/<pkg>/{package.json,index.js}.
cpSync(path.join(ROOT, 'test', 'stubs'), path.join(ROOT, 'node_modules'), { recursive: true })

const mod = await import('../lib/index.js')

test('plugin contract: named exports, no default export', () => {
  assert.equal(mod.name, 'dsh-ricks-clips')
  assert.deepEqual(mod.inject, ['skills'])
  assert.equal(typeof mod.apply, 'function')
  assert.equal(mod.default, undefined)
  assert.ok(mod.Config, 'Config schema is exported')
})

test('skill provider: list returns the ricks-clips candidate', async () => {
  let provider
  const ctx = { skills: { registerProvider: (f) => { provider = f() } } }
  await mod.apply(ctx, {})
  assert.ok(provider, 'apply() registered a provider')
  assert.equal(provider.name, 'dsh-ricks-clips')
  const list = await provider.list()
  assert.equal(list.length, 1)
  assert.equal(list[0].name, 'ricks-clips')
  assert.equal(list[0].rank, 600)
  assert.equal(list[0].source, 'bundled')
  assert.match(list[0].description, /Ricks Clips/)
  assert.ok(existsSync(list[0].locator), 'skill file exists at the locator')
})

test('skill provider: get returns the full skill + Runtime section', async () => {
  let provider
  const ctx = { skills: { registerProvider: (f) => { provider = f() } } }
  await mod.apply(ctx, { mode: 'FIEL' })
  const [cand] = await provider.list()
  const def = await provider.get(cand, {})
  assert.match(def.content, /Ricks Clips Storytime 3D/)
  assert.match(def.content, /## Runtime \(dsh-ricks-clips\)/)
  assert.match(def.content, /blender_minimo\.py/)
  assert.match(def.content, /ensamblar_demo\.py/)
  assert.match(def.content, /FIEL/)
  assert.match(def.content, /55 s\/frame/)
})

test('package manifest: bundle declaration and patch agree', () => {
  const pkg = JSON.parse(readFileSync(path.join(ROOT, 'package.json'), 'utf8'))
  assert.equal(pkg.dsh.bundle.patch, './cordis.patch.yml')
  assert.ok(pkg.files.includes('lib'))
  assert.ok(pkg.files.includes('skills'))
  assert.ok(pkg.files.includes('scripts'))
  assert.ok(pkg.keywords.includes('dsh-plugin'))
  const patch = readFileSync(path.join(ROOT, 'cordis.patch.yml'), 'utf8')
  assert.match(patch, /id: ricks-clips/)
  assert.match(patch, /name: 'dsh-ricks-clips'/)
})
