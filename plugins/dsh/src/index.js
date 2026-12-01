/**
 * DSH bundle：把包内 skills/ 注册为 skill 提供者，把全局用户约束注入系统提示，
 * 并在每条用户消息进入时追加固定提醒。
 *
 * 安装本 bundle 后，十九个软件工程 skill 会出现在会话目录中；约束全文经
 * ctx.systemPrompt.section() 自动注入，无需手动复制 ~/.dsh/AGENTS.md。
 * 若用户级 AGENTS.md 已加载同内容约束（按 sha256 去重），则跳过注入避免重复。
 * 时间由 DSH 自身注入，本模块不重复。
 */
import path from 'node:path'

import { INJECT, NAME, REMINDER, REMINDER_SOURCE } from './constants.js'
import { constraintsSection } from './constraints.js'
import { findPackageRoot } from './paths.js'
import { createSkillsProvider } from './skills.js'

export { parseSkill } from './skills.js'
export { constraintsSection }
export const name = NAME
export const inject = INJECT

const PACKAGE_ROOT = findPackageRoot(import.meta.url)
const SKILLS_ROOT = path.join(PACKAGE_ROOT, 'skills')

export function apply(ctx) {
  const section = constraintsSection(PACKAGE_ROOT)
  if (section) ctx.systemPrompt.section(section)

  ctx.skills.registerProvider(createSkillsProvider(SKILLS_ROOT))

  ctx.on('agent/inbox/inserted', ({ agent, message }) => {
    if (message?.source?.kind !== 'user') return
    try {
      agent.inject({
        content: [{ type: 'text', text: REMINDER }],
        source: { kind: REMINDER_SOURCE },
      })
    } catch {
      // 注入失败不阻断用户消息；下一次用户消息仍会重试。
    }
  })
}
