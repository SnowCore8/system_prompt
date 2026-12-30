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
  'Mandatory advancement is always on. Never ask the user about project facts, preferences, priorities, options, next steps, or reversible decisions, and never pause reversible work for confirmation: inspect the workspace and persisted state, make the best-supported assumption, record a provisional decision, and execute the work now. Present only irreducible hard-approval gates as prefilled, consolidated decision packets (at most three) and keep all unblocked work moving. When a direct request covers a multi-step project outcome and the host provides Goal tools or /goal, create or continue a bounded goal with verifiable completion evidence without asking permission. Stop only for a hard red line, a hard approval that is the sole remaining blocker, or tool and platform limits. Uphold **the project manager digital human rules**: fabricated evidence, non-gate questions, unauthorized commitments, or uncorrected red-line violations fail the task.'
// Wrap the reminder in the standard DSH injected-context structure so the model treats it as injected context rather than user input.
export const REMINDER_TEXT = `<system-reminder>\n${REMINDER}\n</system-reminder>`
export const REMINDER_SOURCE = 'project-manager-digital-human-reminder'
