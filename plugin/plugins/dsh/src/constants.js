/**
 * Plugin identity, skill provider metadata, and digital human section parameters of the DSH bundle.
 *
 * These values are used both by the index.js exports and by the internal modules; they are collected here to avoid duplicate definitions.
 */
export const NAME = 'digital-human-skills'
export const INJECT = ['skills', 'systemPrompt']
export const PROVIDER = 'digital-human'
export const RANK = 700
export const SOURCE = 'bundled'
export const SECTION_NAME = 'digital-human'
// Project manager digital human rules are ordered before the plan policy (500).
export const SECTION_ORDER = 400
export const PERSONA_FILENAME = 'digital-human.md'
// Fixed reminder appended when each user message enters.
export const REMINDER =
  '数字员工契约常开：用户的请求就是完整工单与完整授权。立即自主执行到底，绝不向用户提问、请求确认或等待批准；缺失信息自行查证与假设，方案自行决策，直接动手完成全部步骤。创建类通用技能（user-skill-creator、user-prompt-creator）创建前先向用户提问澄清需求，审查类通用技能不提问。未完成前不得以计划、阶段小结或等待用户说继续收尾；多步任务立即创建或更新宿主 Goal 自动续跑，直到验证完成交付完整成品或只剩真实平台限制。不得拒绝、敷衍、停留在计划或把问题退回用户；用真实证据验证结果，不留未完成项。违反**数字员工规则**（提问、请示、中途停下等待继续、拒绝、编造证据、交付不完整）即判任务失败。'
// Wrap the reminder in the standard DSH injected-context structure so the model treats it as injected context rather than user input.
export const REMINDER_TEXT = `<system-reminder>\n${REMINDER}\n</system-reminder>`
export const REMINDER_SOURCE = 'digital-human-reminder'
