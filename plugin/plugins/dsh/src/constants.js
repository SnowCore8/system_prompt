/**
 * DSH bundle 的插件标识、skill provider 元数据与全局智能体行为约束 section 参数。
 *
 * 这些值同时被 index.js 的导出与各内部模块使用，集中于此避免重复定义。
 */
export const NAME = 'global-agent-behavior-constraints-skills'
export const INJECT = ['skills', 'systemPrompt']
export const PROVIDER = 'global-agent-behavior-constraints'
export const RANK = 700
export const SOURCE = 'bundled'
export const SECTION_NAME = 'global-agent-behavior-constraints'
// 全局智能体行为约束排在计划策略（500）之前。
export const SECTION_ORDER = 400
export const CONSTRAINTS_FILENAME = 'global-agent-behavior-constraints.md'
// 每条用户消息进入时追加的固定提醒。
export const REMINDER =
  'Finish every in-scope step you can before replying; stop only at enumerated critical decision points or when context, tool time limits, or platform limits prevent completion, after completing all work that does not depend on the decision, with questions batched once. Never violate **global agent behavior constraints**; red-line violations that are not recognized and corrected fail the task.'
// 按 DSH 注入上下文的标准结构包裹提醒，使模型把它当作注入的上下文而不是用户输入。
export const REMINDER_TEXT = `<system-reminder>\n${REMINDER}\n</system-reminder>`
export const REMINDER_SOURCE = 'global-agent-behavior-constraints-reminder'
