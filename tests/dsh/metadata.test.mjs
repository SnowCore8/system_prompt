import assert from 'node:assert/strict'
import { readFile, stat } from 'node:fs/promises'
import path from 'node:path'
import test from 'node:test'
import { fileURLToPath } from 'node:url'

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..')
const FORBIDDEN_SVG = ['<script', '<text', '<foreignObject', '<style', '<image', ' onload=']

function resolve(relative) {
  return path.join(ROOT, relative)
}

async function readJson(relative) {
  return JSON.parse(await readFile(resolve(relative), 'utf8'))
}

async function readText(relative) {
  return readFile(resolve(relative), 'utf8')
}

test('manifest exports and ships the display resources', async () => {
  const manifest = await readJson('plugin/package.json')
  assert.equal(manifest.name, '@snowcore8/project-manager-digital-human-dsh')
  assert.deepEqual(manifest.dsh, { bundle: { patch: './plugins/dsh/cordis.patch.yml' } })
  assert.equal(manifest.engines?.dsh, undefined)
  assert.deepEqual(manifest.exports, {
    '.': './plugins/dsh/src/index.js',
    './locale/*.json': './locale/*.json',
    './icon': './icon.svg',
    './package.json': './package.json',
  })
  for (const required of ['plugins/dsh', 'locale', 'docs/DETAIL.md', 'docs/preview.svg', 'icon.svg']) {
    assert.ok(manifest.files.includes(required))
  }
  for (const relative of [
    'plugin/plugins/dsh/src/index.js',
    'plugin/plugins/dsh/cordis.patch.yml',
    'plugin/icon.svg',
  ]) {
    assert.ok((await stat(resolve(relative))).isFile())
  }
})

test('qoder manifest declares the renamed plugin identity', async () => {
  const manifest = await readJson('plugin/plugins/qoder/.qoder-plugin/plugin.json')
  assert.equal(manifest.name, 'project-manager-digital-human')
  assert.equal(manifest.displayName, 'Project Manager Digital Human')
  assert.equal(manifest.category, 'Project Management')
  assert.ok(
    Array.isArray(manifest.tags) &&
      manifest.tags.length > 0 &&
      manifest.tags.every((tag) => typeof tag === 'string' && tag.trim().length > 0),
  )
  assert.equal(manifest.logo, './assets/logo.svg')
  const logo = await readFile(resolve('plugin/plugins/qoder/assets/logo.svg'), 'utf8')
  assert.match(logo, /^<svg /u)
  for (const marker of FORBIDDEN_SVG) assert.ok(!logo.includes(marker))
})

test('locales declare display text and localized detail documents', async () => {
  const details = { en: 'docs/DETAIL.md' }
  for (const language of Object.keys(details)) {
    const locale = await readJson(`plugin/locale/${language}.json`)
    assert.ok(locale.meta.title.trim().length > 0)
    assert.ok(locale.meta.description.trim().length > 0)
    assert.equal(locale.meta.detail, details[language])
    const document = (await readText(`plugin/${details[language]}`)).trim()
    assert.ok(document.length > 0)
    const lines = document
      .split('\n')
      .map((line) => line.trim())
      .filter(Boolean)
    assert.ok(
      lines.some((line) => !/^!\[[^\]]*\]\([^)]+\)$/u.test(line)),
      'detail document must include a text overview',
    )
    assert.ok(document.includes('](preview.svg)'), 'detail document must reference the feature preview')
    assert.ok((await stat(resolve('plugin/docs/preview.svg'))).isFile())
  }
})

test('icon is a self-contained 36px SVG within the metadata limit', async () => {
  const bytes = await readFile(resolve('plugin/icon.svg'))
  assert.ok(bytes.length <= 256 * 1024)
  const svg = bytes.toString('utf8')
  assert.match(svg, /^<svg width="36" height="36" viewBox="0 0 36 36"/u)
  for (const marker of FORBIDDEN_SVG) assert.ok(!svg.includes(marker))
})

test('preview is a self-contained 640x300 feature image', async () => {
  const svg = await readText('plugin/docs/preview.svg')
  assert.match(svg, /^<svg width="640" height="300" viewBox="0 0 640 300"/u)
  for (const marker of FORBIDDEN_SVG) assert.ok(!svg.includes(marker))
})
