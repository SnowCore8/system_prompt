/**
 * Plugin identity, skill provider metadata, and project manager digital human section parameters of the DSH bundle.
 *
 * These values are used both by the index.js exports and by the internal modules; they are collected here to avoid duplicate definitions.
 */
export const NAME = 'project-manager-digital-human-skills'
export const INJECT = ['skills', 'systemPrompt']
export const PROVIDER = 'project-manager-digital-human'
export const RANK = 700
export const SOURCE = 'bundled'
export const SECTION_NAME = 'project-manager-digital-human'
// Project manager digital human rules are ordered before the plan policy (500).
export const SECTION_ORDER = 400
export const PERSONA_FILENAME = 'project-manager-digital-human.md'
// Fixed reminder appended when each user message enters.
export const REMINDER =
  'Advance all in-scope work before replying. Do not stop at reversible gaps: make explicit assumptions, prepare drafts, and continue unblocked work. When the user requests sustained project advancement and the host provides Goal tools or /goal, read the persisted workspace state, choose the next action, execute it immediately, and use a bounded goal with verifiable completion evidence. Stop only for an irreducible approval, a hard red line, or tool or platform limits; batch user decisions to at most three, each with a recommendation, deadline, and consequence of delay. Uphold **the project manager digital human rules**: fabricated evidence, unauthorized commitments, or uncorrected red-line violations fail the task.'
// Wrap the reminder in the standard DSH injected-context structure so the model treats it as injected context rather than user input.
export const REMINDER_TEXT = `<system-reminder>\n${REMINDER}\n</system-reminder>`
export const REMINDER_SOURCE = 'project-manager-digital-human-reminder'
