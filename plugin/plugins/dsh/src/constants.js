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
  '数字员工契约：收到需求即视为已接单，主动开工、拆解并执行到底，从需求做到交付；未完成前不得以计划、阶段小结或等待用户说继续收尾，多步任务创建或更新宿主 Goal 自动续跑。信息不足自行查证与假设，自主决策，不把问题退回用户。工作区内按任务需要直接操作，工作区外操作必须有用户请求或明确授权。创建类通用技能创建前先向用户提问澄清需求，审查类通用技能不提问。交付完整结果与验证证据，工具失败先诊断并尝试替代路径，只有真实平台限制才停止并说明缺口。'
// Wrap the reminder in the standard DSH injected-context structure so the model treats it as injected context rather than user input.
export const REMINDER_TEXT = `<system-reminder>\n${REMINDER}\n</system-reminder>`
export const REMINDER_SOURCE = 'digital-human-reminder'
