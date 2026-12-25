/**
 * DSH bundle：把包内 skills/ 注册为 skill 提供者，把全局智能体行为约束注入系统提示，
 * 并在每条用户消息进入时追加包在 <system-reminder> 中的固定提醒。
 *
 * 安装本 bundle 后，十四个编码 skill 会出现在会话目录中；约束全文经
 * ctx.systemPrompt.section() 自动注入，无需手动复制 ~/.dsh/AGENTS.md。
 * 若用户级 AGENTS.md 已加载同内容约束（按 sha256 去重），则跳过注入避免重复。
 * 时间由 DSH 自身注入，本模块不重复。
 */
import { randomUUID } from 'node:crypto'
import path from 'node:path'

import { INJECT, NAME, REMINDER_SOURCE, REMINDER_TEXT } from './constants.js'
import { constraintsSection } from './constraints.js'
import { findPackageRoot } from './paths.js'
import { createSkillsProvider } from './skills.js'

export { parseSkill } from './skills.js'
export { constraintsSection }
export const name = NAME
export const inject = INJECT

const PACKAGE_ROOT = findPackageRoot(import.meta.url)
const SKILLS_ROOT = path.join(PACKAGE_ROOT, 'skills')
// 每条用户消息只提醒一次；DSH 在 returnClaims/restoreInterrupted 时会重新插入同一条消息。
const REMINDER_MEMORY = 512

export function apply(ctx) {
  const section = constraintsSection(PACKAGE_ROOT)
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
      // 注入失败不阻断用户消息；下一次用户消息仍会重试。
    }
  })
}

/**
 * 记住已提醒的用户消息 id，并在窗口溢出时淘汰最早的一项。
 * @param {Set<string>} reminded 已提醒集合
 * @param {string} id 用户消息 id
 */
function rememberReminder(reminded, id) {
  reminded.add(id)
  if (reminded.size <= REMINDER_MEMORY) return
  const [oldest] = reminded
  reminded.delete(oldest)
}
