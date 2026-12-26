/**
 * Plugin identity, skill provider metadata, and global agent behavior constraints section parameters of the DSH bundle.
 *
 * These values are used both by the index.js exports and by the internal modules; they are collected here to avoid duplicate definitions.
 */
export const NAME = 'global-agent-behavior-constraints-skills'
export const INJECT = ['skills', 'systemPrompt']
export const PROVIDER = 'global-agent-behavior-constraints'
export const RANK = 700
export const SOURCE = 'bundled'
export const SECTION_NAME = 'global-agent-behavior-constraints'
// Global agent behavior constraints are ordered before the plan policy (500).
export const SECTION_ORDER = 400
export const CONSTRAINTS_FILENAME = 'global-agent-behavior-constraints.md'
// Fixed reminder appended when each user message enters.
export const REMINDER =
  'Continue all in-scope work before replying. Stop only at an enumerated critical decision point or when context, tool time, or platform limits make completion impossible; finish all work that does not depend on the decision and batch questions once. Never violate **global agent behavior constraints**: unrecognized or uncorrected red-line violations fail the task.'
// Wrap the reminder in the standard DSH injected-context structure so the model treats it as injected context rather than user input.
export const REMINDER_TEXT = `<system-reminder>\n${REMINDER}\n</system-reminder>`
export const REMINDER_SOURCE = 'global-agent-behavior-constraints-reminder'
