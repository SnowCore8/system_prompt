/**
 * DSH bundle: register the packaged skills/ as a skill provider, inject the project manager digital human rules into the system prompt,
 * and append a fixed reminder wrapped in <system-reminder> whenever a user message enters.
 *
 * After installing this bundle, the seventeen project management skills and four skill and prompt engineering skills appear in the session catalog; the full rules text is
 * injected automatically via ctx.systemPrompt.section(), with no need to copy ~/.dsh/AGENTS.md manually.
 * If a user-level AGENTS.md already loads rules with identical content (deduplicated by sha256), injection is skipped to avoid duplication.
 * Time is injected by DSH itself; this module does not duplicate it.
 */
import { randomUUID } from 'node:crypto'
import path from 'node:path'

import { INJECT, NAME, REMINDER_SOURCE, REMINDER_TEXT } from './constants.js'
import { findPackageRoot } from './paths.js'
import { personaSection } from './persona.js'
import { createSkillsProvider } from './skills.js'

export { parseSkill } from './skills.js'
export { personaSection }
export const name = NAME
export const inject = INJECT

const PACKAGE_ROOT = findPackageRoot(import.meta.url)
const SKILLS_ROOT = path.join(PACKAGE_ROOT, 'skills')
// Remind only once per user message; DSH re-inserts the same message during returnClaims/restoreInterrupted.
const REMINDER_MEMORY = 512

export function apply(ctx) {
  const section = personaSection(PACKAGE_ROOT)
  if (section) ctx.effect(() => ctx.systemPrompt.section(section))

  ctx.effect(() => ctx.skills.registerProvider(createSkillsProvider(SKILLS_ROOT)))

  const reminded = new Set()
  ctx.on('agent/inbox/inserted', ({ agent, message }) => {
    if (message?.source?.kind !== 'user') return
    const id = message.id
    if (typeof id === 'string' && reminded.has(id)) return
    try {
      agent.inject({
        id: randomUUID(),
        role: 'user',
        content: [{ type: 'text', text: REMINDER_TEXT }],
        source: { kind: REMINDER_SOURCE, form: 'instructions' },
      })
      if (typeof id === 'string') rememberReminder(reminded, id)
    } catch {
      // Injection failure does not block the user message; the next user message retries.
    }
  })
}

/**
 * Remember the id of a reminded user message, evicting the earliest entry when the window overflows.
 * @param {Set<string>} reminded set of reminded ids
 * @param {string} id user message id
 */
function rememberReminder(reminded, id) {
  reminded.add(id)
  if (reminded.size <= REMINDER_MEMORY) return
  const [oldest] = reminded
  reminded.delete(oldest)
}
