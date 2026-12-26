/**
 * Parsing of the packaged skills/ and skill provider construction.
 */
import { readdir, readFile } from 'node:fs/promises'
import path from 'node:path'

import { PROVIDER, RANK, SOURCE } from './constants.js'

const NAME_PATTERN = /^[a-z0-9]+(?:-[a-z0-9]+)*$/

function unquote(value) {
  const text = value.trim()
  if (text.length >= 2 && (text[0] === '"' || text[0] === "'") && text.at(-1) === text[0]) {
    return text.slice(1, -1)
  }
  return text
}

function parseBoolean(value) {
  if (value === undefined) return undefined
  const text = unquote(value).toLowerCase()
  if (['true', 'yes', 'on', '1'].includes(text)) return true
  if (['false', 'no', 'off', '0'].includes(text)) return false
  return null
}

/**
 * Parse the frontmatter and body of a single SKILL.md.
 * @param {string} raw full text of SKILL.md
 * @returns {{name:string, description:string, whenToUse?:string, invocation:object, content:string}|undefined}
 *   Returns undefined when the frontmatter is missing, the name is invalid, or the description is empty.
 */
export function parseSkill(raw) {
  const match = /^---\r?\n([\s\S]*?)\r?\n---\r?\n?([\s\S]*)$/.exec(raw)
  if (!match) return undefined
  const fields = {}
  for (const line of match[1].split(/\r?\n/)) {
    const pair = /^([A-Za-z][\w-]*):\s*(.*)$/.exec(line)
    if (pair && pair[1] in fields === false) fields[pair[1]] = pair[2]
  }
  const skillName = unquote(fields.name ?? '')
  const description = unquote(fields.description ?? '')
  if (!NAME_PATTERN.test(skillName) || description.length === 0) return undefined
  const modelFlag = parseBoolean(fields['disable-model-invocation'])
  const userFlag = parseBoolean(fields['user-invocable'])
  if (modelFlag === null || userFlag === null) return undefined
  const whenToUse = unquote(fields.whenToUse ?? '')
  return {
    name: skillName,
    description,
    ...(whenToUse ? { whenToUse } : {}),
    invocation: {
      modelInvocable: modelFlag !== true,
      userInvocable: userFlag !== false,
    },
    content: match[2].trim(),
  }
}

/**
 * Read and parse SKILL.md; return undefined when the file is missing or the format is invalid.
 * @param {string} file path to SKILL.md
 * @returns {Promise<ReturnType<typeof parseSkill>>}
 */
export async function readSkill(file) {
  try {
    return parseSkill(await readFile(file, 'utf8'))
  } catch {
    return undefined
  }
}

/**
 * Create the provider factory registered with ctx.skills.registerProvider.
 * @param {string} skillsRoot the packaged skills/ directory
 * @returns {() => {name:string, list:Function, get:Function}}
 */
export function createSkillsProvider(skillsRoot) {
  return () => ({
    name: PROVIDER,
    async list() {
      let entries
      try {
        entries = await readdir(skillsRoot, { withFileTypes: true })
      } catch (error) {
        if (error?.code === 'ENOENT') return { candidates: [], complete: false }
        throw error
      }
      const candidates = []
      let complete = true
      for (const entry of entries.sort((a, b) => a.name.localeCompare(b.name))) {
        if (!entry.isDirectory()) continue
        const directory = path.join(skillsRoot, entry.name)
        const file = path.join(directory, 'SKILL.md')
        const parsed = await readSkill(file)
        if (!parsed) {
          complete = false
          continue
        }
        candidates.push({
          name: parsed.name,
          description: parsed.description,
          ...(parsed.whenToUse ? { whenToUse: parsed.whenToUse } : {}),
          invocation: parsed.invocation,
          provider: PROVIDER,
          source: SOURCE,
          rank: RANK,
          locator: { file, directory },
          resourceBase: { kind: 'directory', path: directory },
          path: file,
        })
      }
      return { candidates, complete }
    },
    async get(candidate) {
      const locator = candidate?.locator
      if (!locator?.file) return undefined
      const parsed = await readSkill(locator.file)
      if (!parsed) return undefined
      return {
        name: parsed.name,
        description: parsed.description,
        ...(parsed.whenToUse ? { whenToUse: parsed.whenToUse } : {}),
        invocation: parsed.invocation,
        provider: PROVIDER,
        source: SOURCE,
        rank: RANK,
        locator,
        resourceBase: { kind: 'directory', path: locator.directory },
        path: locator.file,
        content: parsed.content,
      }
    },
  })
}
