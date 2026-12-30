import assert from 'node:assert/strict'
import { mkdir, mkdtemp, readdir, readFile, rm, writeFile } from 'node:fs/promises'
import os from 'node:os'
import path from 'node:path'
import test from 'node:test'
import { fileURLToPath, pathToFileURL } from 'node:url'

import {
  INJECT,
  NAME,
  PROVIDER,
  RANK,
  REMINDER,
  REMINDER_SOURCE,
  REMINDER_TEXT,
  SECTION_NAME,
  SECTION_ORDER,
  SOURCE,
} from '../../plugin/plugins/dsh/src/constants.js'
import {
  apply,
  inject,
  name,
  parseSkill as reexportedParseSkill,
  personaSection as reexportedPersonaSection,
} from '../../plugin/plugins/dsh/src/index.js'
import { findPackageRoot, userInstructionFiles } from '../../plugin/plugins/dsh/src/paths.js'
import { personaSection, sha256 } from '../../plugin/plugins/dsh/src/persona.js'
import { createSkillsProvider, parseSkill } from '../../plugin/plugins/dsh/src/skills.js'

const PACKAGE_ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..', 'plugin')

async function temporaryDirectory(t, prefix) {
  const directory = await mkdtemp(path.join(os.tmpdir(), prefix))
  t.after(() => rm(directory, { recursive: true, force: true }))
  return directory
}

async function createRulesPackage(t, body) {
  const root = await temporaryDirectory(t, 'dsh-persona-')
  await mkdir(path.join(root, 'rules'))
  await writeFile(path.join(root, 'rules', 'project-manager-digital-human.md'), body, 'utf8')
  return root
}

function setEnvironment(key, value) {
  const previous = process.env[key]
  process.env[key] = value
  return () => {
    if (previous === undefined) delete process.env[key]
    else process.env[key] = previous
  }
}

async function withIsolatedUserHomes(t, callback) {
  const dshHome = await temporaryDirectory(t, 'dsh-home-')
  const agentsHome = await temporaryDirectory(t, 'agents-home-')
  const restoreDshHome = setEnvironment('DSH_HOME', dshHome)
  const restoreAgentsHome = setEnvironment('DSH_AGENTS_HOME', agentsHome)
  try {
    return await callback({ dshHome, agentsHome })
  } finally {
    restoreDshHome()
    restoreAgentsHome()
  }
}

function createContext() {
  const factories = []
  const sections = []
  const handlers = {}
  const effects = []
  const disposals = []
  const ctx = {
    skills: {
      registerProvider(factory) {
        factories.push(factory)
        return () => disposals.push('skills')
      },
    },
    systemPrompt: {
      section(entry) {
        sections.push(entry)
        return () => disposals.push('section')
      },
    },
    effect(callback) {
      const dispose = callback()
      let active = true
      const effect = () => {
        if (!active) return
        active = false
        dispose()
      }
      effects.push(effect)
      return effect
    },
    on(event, handler) {
      handlers[event] ??= []
      handlers[event].push(handler)
    },
  }
  apply(ctx)
  assert.equal(factories.length, 1)
  return { provider: factories[0](), sections, handlers, effects, disposals }
}

test('constants keep the bundle identity and injection contract', () => {
  assert.equal(NAME, 'project-manager-digital-human-skills')
  assert.deepEqual(INJECT, ['skills', 'systemPrompt'])
  assert.equal(PROVIDER, 'project-manager-digital-human')
  assert.equal(RANK, 700)
  assert.equal(SOURCE, 'bundled')
  assert.equal(SECTION_NAME, 'project-manager-digital-human')
  assert.equal(SECTION_ORDER, 400)
  assert.equal(
    REMINDER,
    'Mandatory advancement is always on. Never ask the user about project facts, preferences, priorities, options, next steps, or reversible decisions, and never pause reversible work for confirmation: inspect the workspace and persisted state, make the best-supported assumption, record a provisional decision, and execute the work now. Present only irreducible hard-approval gates as prefilled, consolidated decision packets (at most three) and keep all unblocked work moving. When a direct request covers a multi-step project outcome and the host provides Goal tools or /goal, create or continue a bounded goal with verifiable completion evidence without asking permission. Stop only for a hard red line, a hard approval that is the sole remaining blocker, or tool and platform limits. Uphold **the project manager digital human rules**: fabricated evidence, non-gate questions, unauthorized commitments, or uncorrected red-line violations fail the task.',
  )
  assert.equal(REMINDER_TEXT, `<system-reminder>\n${REMINDER}\n</system-reminder>`)
  assert.equal(REMINDER_SOURCE, 'project-manager-digital-human-reminder')
})

test('index exports the bundle identity and re-exports helpers', () => {
  assert.equal(name, NAME)
  assert.deepEqual(inject, INJECT)
  assert.equal(typeof apply, 'function')
  assert.equal(reexportedPersonaSection, personaSection)
  assert.equal(reexportedParseSkill, parseSkill)
})

test('list returns the twenty-one bundled skills', async () => {
  const { provider } = createContext()
  const { candidates, complete } = await provider.list()
  const directories = (await readdir(path.join(PACKAGE_ROOT, 'skills'))).filter((entry) => !entry.startsWith('.'))
  assert.equal(complete, true)
  assert.equal(candidates.length, 21)
  assert.equal(candidates.length, directories.length)
  assert.deepEqual(
    candidates.map((item) => item.name),
    [...candidates.map((item) => item.name)].sort(),
  )
  assert.equal(provider.name, PROVIDER)
  for (const candidate of candidates) {
    assert.ok(candidate.description.length > 0)
    assert.equal(candidate.provider, PROVIDER)
    assert.equal(candidate.source, SOURCE)
    assert.equal(candidate.rank, RANK)
    assert.deepEqual(candidate.invocation, { modelInvocable: true, userInvocable: true })
  }
})

test('get loads the markdown body without frontmatter', async () => {
  const { provider } = createContext()
  const { candidates } = await provider.list()
  const [candidate] = candidates
  const definition = await provider.get(candidate)
  assert.ok(definition)
  assert.ok(definition.content.length > 100)
  assert.ok(!definition.content.startsWith('---'))
  assert.match(definition.content, /^#/u)
  assert.equal(definition.name, candidate.name)
  assert.equal(definition.provider, PROVIDER)
  assert.equal(definition.source, SOURCE)
  assert.equal(definition.rank, RANK)
  assert.deepEqual(definition.locator, candidate.locator)
})

test('get returns undefined for a missing file', async () => {
  const { provider } = createContext()
  const definition = await provider.get({ locator: { file: path.join(PACKAGE_ROOT, 'skills', 'missing', 'SKILL.md') } })
  assert.equal(definition, undefined)
  assert.equal(await provider.get({}), undefined)
})

test('createSkillsProvider lists and loads skill definitions', async (t) => {
  const skillsRoot = await temporaryDirectory(t, 'dsh-skills-')
  const skillDirectory = path.join(skillsRoot, 'demo-skill')
  await mkdir(skillDirectory)
  const skillFile = path.join(skillDirectory, 'SKILL.md')
  const raw = [
    '---',
    'name: demo-skill',
    'description: demo skill',
    'whenToUse: when a demo is needed',
    '---',
    '',
    '# Demo',
    '',
    'Body content.',
    '',
  ].join('\n')
  await writeFile(skillFile, raw, 'utf8')
  const provider = createSkillsProvider(skillsRoot)()
  assert.equal(provider.name, PROVIDER)
  const { candidates, complete } = await provider.list()
  assert.equal(complete, true)
  assert.equal(candidates.length, 1)
  const [candidate] = candidates
  assert.equal(candidate.name, 'demo-skill')
  assert.equal(candidate.description, 'demo skill')
  assert.equal(candidate.whenToUse, 'when a demo is needed')
  assert.equal(candidate.provider, PROVIDER)
  assert.equal(candidate.source, SOURCE)
  assert.equal(candidate.rank, RANK)
  assert.deepEqual(candidate.invocation, { modelInvocable: true, userInvocable: true })
  assert.deepEqual(candidate.locator, { file: skillFile, directory: skillDirectory })
  assert.deepEqual(candidate.resourceBase, { kind: 'directory', path: skillDirectory })
  assert.equal(candidate.path, skillFile)
  const definition = await provider.get(candidate)
  assert.ok(definition)
  assert.equal(definition.content, '# Demo\n\nBody content.')
  assert.equal(definition.path, skillFile)
  assert.equal(await provider.get({ locator: { file: path.join(skillDirectory, 'missing.md') } }), undefined)
})

test('list marks discovery incomplete when a SKILL.md is malformed', async (t) => {
  const skillsRoot = await temporaryDirectory(t, 'dsh-skills-malformed-')
  await mkdir(path.join(skillsRoot, 'valid-skill'))
  await writeFile(
    path.join(skillsRoot, 'valid-skill', 'SKILL.md'),
    '---\nname: valid-skill\ndescription: valid skill\n---\n\n# Valid\n',
    'utf8',
  )
  await mkdir(path.join(skillsRoot, 'broken-skill'))
  await writeFile(path.join(skillsRoot, 'broken-skill', 'SKILL.md'), 'no frontmatter', 'utf8')
  const provider = createSkillsProvider(skillsRoot)()
  const { candidates, complete } = await provider.list()
  assert.equal(complete, false)
  assert.deepEqual(
    candidates.map((candidate) => candidate.name),
    ['valid-skill'],
  )
})

test('list returns an empty array when the skills root is missing', async (t) => {
  const root = path.join(await temporaryDirectory(t, 'dsh-skills-missing-'), 'missing')
  const provider = createSkillsProvider(root)()
  assert.deepEqual(await provider.list(), { candidates: [], complete: false })
})

test('parseSkill keeps frontmatter and invocation parsing', () => {
  const parsed = parseSkill(
    '---\nname: demo-skill\ndescription: "demo skill"\nwhenToUse: when a demo is needed\nuser-invocable: false\ndisable-model-invocation: true\n---\n\n# Demo\n\n',
  )
  assert.ok(parsed)
  assert.equal(parsed.name, 'demo-skill')
  assert.equal(parsed.description, 'demo skill')
  assert.equal(parsed.whenToUse, 'when a demo is needed')
  assert.deepEqual(parsed.invocation, { modelInvocable: false, userInvocable: false })
  assert.equal(parsed.content, '# Demo')
  assert.equal(parseSkill('no frontmatter'), undefined)
  assert.equal(parseSkill('---\nname: Bad_Name\ndescription: x\n---\n'), undefined)
  assert.equal(parseSkill('---\nname: demo-skill\ndescription: x\nuser-invocable: maybe\n---\n'), undefined)
  assert.equal(parseSkill('---\nname: demo-skill\ndescription:\n---\n'), undefined)
})

test('sha256 returns a stable hex digest', () => {
  assert.equal(sha256('abc'), 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad')
})

test('userInstructionFiles returns only the two user-level AGENTS.md candidates', () => {
  // The expected values go through path.resolve just like the implementation: on win32, resolving a root-relative path prepends the current drive letter, while join does not.
  assert.deepEqual(userInstructionFiles({ DSH_HOME: '/dsh-home', DSH_AGENTS_HOME: '/agents-home' }, '/home/tester'), [
    path.join(path.resolve('/dsh-home'), 'AGENTS.md'),
    path.join(path.resolve('/agents-home'), 'AGENTS.md'),
  ])
  assert.deepEqual(userInstructionFiles({}, '/home/tester'), [
    path.join(path.resolve('/home/tester/.dsh'), 'AGENTS.md'),
    path.join(path.resolve('/home/tester/.agents'), 'AGENTS.md'),
  ])
  assert.deepEqual(userInstructionFiles({ DSH_HOME: '~/dsh-home', DSH_AGENTS_HOME: '~/agents-home' }, '/home/tester'), [
    path.resolve('/home/tester/dsh-home/AGENTS.md'),
    path.resolve('/home/tester/agents-home/AGENTS.md'),
  ])
  assert.deepEqual(userInstructionFiles({ DSH_HOME: '   ' }, '/home/tester'), [
    path.join(path.resolve('/home/tester/.dsh'), 'AGENTS.md'),
    path.join(path.resolve('/home/tester/.agents'), 'AGENTS.md'),
  ])
})

test('findPackageRoot locates the bundle root from the plugin module', () => {
  const moduleUrl = pathToFileURL(path.join(PACKAGE_ROOT, 'plugins', 'dsh', 'src', 'index.js')).href
  assert.equal(findPackageRoot(moduleUrl), PACKAGE_ROOT)
})

test('findPackageRoot walks up to the nearest package.json', async (t) => {
  const root = await temporaryDirectory(t, 'dsh-package-')
  const sourceDirectory = path.join(root, 'plugins', 'dsh', 'src')
  await mkdir(sourceDirectory, { recursive: true })
  await writeFile(path.join(root, 'package.json'), '{}', 'utf8')
  const moduleUrl = pathToFileURL(path.join(sourceDirectory, 'index.js')).href
  assert.equal(findPackageRoot(moduleUrl), root)
})

test('personaSection returns the stable section metadata', async (t) => {
  const body = '# Metadata rules\n\nMARKER-dsh-metadata-8f1c\n'
  const root = await createRulesPackage(t, body)
  await withIsolatedUserHomes(t, async () => {
    const section = personaSection(root)
    assert.ok(section)
    assert.equal(section.name, SECTION_NAME)
    assert.equal(section.order, SECTION_ORDER)
    assert.equal(section.interpolate, false)
    assert.equal(section.text, body.trim())
  })
})

test('personaSection dedupes against a matching user AGENTS.md', async (t) => {
  const body = '# Test rules\n\nMARKER-dsh-dedupe-5e2d\n'
  const root = await createRulesPackage(t, body)
  await withIsolatedUserHomes(t, async ({ dshHome }) => {
    await writeFile(path.join(dshHome, 'AGENTS.md'), body, 'utf8')
    assert.equal(personaSection(root), undefined)
  })
})

test('personaSection dedupes across CRLF and trailing whitespace', async (t) => {
  const body = '# Test rules\n\nMARKER-dsh-dedupe-crlf-6b1f\n'
  const root = await createRulesPackage(t, body)
  await withIsolatedUserHomes(t, async ({ dshHome }) => {
    await writeFile(path.join(dshHome, 'AGENTS.md'), `${body}\n`.replace(/\n/g, '\r\n'), 'utf8')
    assert.equal(personaSection(root), undefined)
  })
})

test('personaSection dedupes against the DSH_AGENTS_HOME AGENTS.md', async (t) => {
  const body = '# Test rules\n\nMARKER-dsh-agents-home-7a3e\n'
  const root = await createRulesPackage(t, body)
  await withIsolatedUserHomes(t, async ({ agentsHome }) => {
    await writeFile(path.join(agentsHome, 'AGENTS.md'), body, 'utf8')
    assert.equal(personaSection(root), undefined)
  })
})

test('personaSection returns undefined when the rules file is missing', async (t) => {
  const root = await temporaryDirectory(t, 'dsh-persona-missing-')
  assert.equal(personaSection(root), undefined)
})

test('apply registers only the persona section', async (t) => {
  await withIsolatedUserHomes(t, async () => {
    const { sections } = createContext()
    assert.deepEqual(
      sections.map((item) => item.name),
      [SECTION_NAME],
    )
    assert.equal(sections.length, 1)
    assert.equal(sections[0].order, SECTION_ORDER)
    assert.equal(sections[0].interpolate, false)
  })
})

test('apply injects one reminder per user message', async (t) => {
  await withIsolatedUserHomes(t, async () => {
    const { handlers } = createContext()
    const injected = []
    const agent = {
      inject(message) {
        injected.push(message)
      },
    }
    const handler = handlers['agent/inbox/inserted'][0]
    handler({ agent, message: { id: 'user-1', source: { kind: 'user' } } })
    handler({ agent, message: { id: 'user-2', source: { kind: 'user' } } })
    handler({ agent, message: { id: 'tool-1', source: { kind: 'tool' } } })
    handler({ agent, message: { id: 'reminder-1', source: { kind: REMINDER_SOURCE } } })
    assert.equal(injected.length, 2)
    assert.match(injected[0].id, /^[0-9a-f-]{36}$/u)
    assert.equal(injected[0].role, 'user')
    assert.deepEqual(injected[0].content, [{ type: 'text', text: REMINDER_TEXT }])
    assert.deepEqual(injected[0].source, { kind: REMINDER_SOURCE, form: 'instructions' })
  })
})

test('apply dedupes a re-emitted user message', async (t) => {
  await withIsolatedUserHomes(t, async () => {
    const { handlers } = createContext()
    const injected = []
    const agent = {
      inject(message) {
        injected.push(message)
      },
    }
    const handler = handlers['agent/inbox/inserted'][0]
    const message = { id: 'user-1', source: { kind: 'user' } }
    handler({ agent, message })
    handler({ agent, message })
    assert.equal(injected.length, 1)
  })
})

test('apply retries a reminder after an injection failure', async (t) => {
  await withIsolatedUserHomes(t, async () => {
    const { handlers } = createContext()
    let attempts = 0
    const agent = {
      inject() {
        attempts += 1
        if (attempts === 1) throw new Error('inbox closed')
      },
    }
    const handler = handlers['agent/inbox/inserted'][0]
    const message = { id: 'user-1', source: { kind: 'user' } }
    handler({ agent, message })
    handler({ agent, message })
    assert.equal(attempts, 2)
  })
})

test('apply owns both registrations as plugin effects', async (t) => {
  await withIsolatedUserHomes(t, async () => {
    const { effects, disposals } = createContext()
    assert.equal(effects.length, 2)
    for (const effect of effects) effect()
    assert.deepEqual(disposals, ['section', 'skills'])
    for (const effect of effects) effect()
    assert.deepEqual(disposals, ['section', 'skills'])
  })
})

test('apply skips the persona section when a user AGENTS.md already has it', async (t) => {
  const personaText = await readFile(path.join(PACKAGE_ROOT, 'rules', 'project-manager-digital-human.md'), 'utf8')
  await withIsolatedUserHomes(t, async ({ dshHome }) => {
    await writeFile(path.join(dshHome, 'AGENTS.md'), personaText, 'utf8')
    const { sections } = createContext()
    assert.deepEqual(sections, [])
  })
})

test('personaSection preserves literal text including frontmatter and placeholders', async (t) => {
  const body = '---\nname: x\n---\n\nBody {{missing variable}}.\n'
  const root = await createRulesPackage(t, body)
  await withIsolatedUserHomes(t, async () => {
    const section = personaSection(root)
    assert.ok(section)
    assert.equal(section.interpolate, false)
    // With interpolate: false the raw text is preserved as-is, including frontmatter and {{}} placeholders.
    assert.match(section.text, /\{\{missing variable\}\}/u)
    assert.match(section.text, /^---/u)
  })
})
