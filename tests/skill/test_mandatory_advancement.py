#!/usr/bin/env python3
"""数字员工强制推进与完整授权契约检查。

规则、4 个技能、execute-requirement 命令与两端提醒必须禁止提问、请求确认与等待批准，
要求完整授权、自主决策、立即执行与证据验证，并清除旧的项目经理审批门禁提法。
只使用标准库 unittest：
    python3 -B -m unittest discover -s tests/skill -p 'test_*.py'
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
PLUGIN = REPO / "plugin"
RULES = PLUGIN / "rules" / "digital-human.md"
SKILLS = sorted((PLUGIN / "skills").glob("*/SKILL.md"))
SKILL_DOCS = sorted((PLUGIN / "skills").glob("**/*.md"))
COMMAND = PLUGIN / "shared" / "commands" / "execute-requirement.md"
HOOK = PLUGIN / "shared" / "scripts" / "inject-persona.js"
CONSTANTS = PLUGIN / "plugins" / "dsh" / "src" / "constants.js"
REMINDER = re.compile(r"^(?:export )?const REMINDER =\s*'([^']*)'", re.M)
FORBIDDEN = (
    re.compile(r"项目经理|Project Manager|project-manager", re.I),
    re.compile(r"hard approval|decision packet|waiting-on|escalat|pending approval|approver|per-instance", re.I),
    re.compile(r"审批门禁|硬审批|审批边界|决策包|等待清单|上报升级|等待用户批准|等待用户决定|需经批准|需要批准|获得批准|签字批准|决策权"),
    re.compile(r"\bask one focused question\b|\bask only\b|\bask first\b|open questions and continue", re.I),
    re.compile(r"征求[^。；\n]*同意"),
)


class DigitalHumanContractTest(unittest.TestCase):
    def test_rules_declare_full_authorization_and_mandatory_advancement(self) -> None:
        text = RULES.read_text(encoding="utf-8")
        for phrase in (
            "# 数字员工",
            "## 角色与使命",
            "## 完整授权与执行",
            "## 强制推进与完整交付",
            "## 目标驱动推进",
            "## 持久化工作区状态",
            "## 证据与验证",
            "### 技能索引",
            "**绝不向用户提出任何问题、请求确认、请求批准或等待指令；提问、请示或停顿即判任务失败。**",
            "中途停下、以计划或阶段小结收尾、等待用户说继续",
            "**不在任务未完成时结束回合等待用户说继续；以计划、阶段小结或\"下一步将……\"收尾即判任务失败。**",
            "多步任务在开始前立即创建或更新宿主有界 Goal",
            "缺少信息不是提问的理由",
            "禁止最小实现",
            "用户提出请求即授权你完成该请求所需的一切步骤",
            "**完整授权**",
            "**非门禁提问**",
            "`.digital-human/`",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_rules_do_not_restore_gating_permissions(self) -> None:
        for path in [RULES, COMMAND, *SKILL_DOCS]:
            text = path.read_text(encoding="utf-8")
            for pattern in FORBIDDEN:
                with self.subTest(doc=path.relative_to(REPO).as_posix(), pattern=pattern.pattern):
                    self.assertIsNone(pattern.search(text), "文档恢复了旧的项目经理审批或提问提法")

    def test_skill_question_contract(self) -> None:
        self.assertEqual(len(SKILLS), 4, "内置技能数量必须保持 4 个")
        for path in SKILLS:
            with self.subTest(skill=path.parent.name):
                text = path.read_text(encoding="utf-8")
                if path.parent.name in ("user-skill-creator", "user-prompt-creator"):
                    self.assertIn("创建前必须先完成澄清提问", text, "创建类通用技能必须先完成创建前澄清提问")
                    self.assertIn("向用户提问", text, "创建类通用技能必须向用户提问")
                    self.assertNotIn("不得向用户提问", text, "创建类通用技能不得禁止向用户提问")
                else:
                    self.assertIn("不得向用户提问", text, "技能必须禁止向用户提问")

    def test_command_forbids_user_questions(self) -> None:
        text = COMMAND.read_text(encoding="utf-8")
        for phrase in ("不得向用户提问", "不向用户提问", "请求确认", "等待批准", "强制推进"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_runtime_reminders_match_and_declare_digital_human_contract(self) -> None:
        hook_match = REMINDER.search(HOOK.read_text(encoding="utf-8"))
        dsh_match = REMINDER.search(CONSTANTS.read_text(encoding="utf-8"))
        self.assertIsNotNone(hook_match, "未找到 Qoder 钩子提醒")
        self.assertIsNotNone(dsh_match, "未找到 DSH 提醒")
        reminder = hook_match.group(1)
        self.assertEqual(reminder, dsh_match.group(1), "Qoder 与 DSH 提醒不一致")
        for phrase in (
            "数字员工契约常开",
            "完整工单与完整授权",
            "绝不向用户提问、请求确认或等待批准",
            "自行查证与假设",
            "直接动手完成全部步骤",
            "真实证据验证结果",
            "交付完整成品",
            "等待用户说继续",
            "Goal 自动续跑",
            "判任务失败",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, reminder)


if __name__ == "__main__":
    unittest.main()
