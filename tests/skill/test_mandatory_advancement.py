#!/usr/bin/env python3
"""数字员工契约检查。

检查规则、4 个通用技能、execute-requirement 命令与两端提醒符合数字员工工作方式与唯一操作边界。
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
    re.compile(r"open questions and continue", re.I),
)


class DigitalEmployeeContractTest(unittest.TestCase):
    def test_rules_declare_digital_employee_work_model(self) -> None:
        text = RULES.read_text(encoding="utf-8")
        for phrase in (
            "# 数字员工",
            "## 岗位与职责",
            "## 工作方式",
            "## 交付与质量",
            "## 操作边界",
            "## 记忆与工作目录",
            "## 技能",
            "主动开工",
            "从需求到交付闭环",
            "等待用户说继续",
            "多步任务创建或更新宿主 Goal 自动续跑",
            "**工作区外的操作必须先有用户请求或明确授权**",
            "`.digital-human/`",
            "`user-skill-creator`",
            "`user-prompt-review`",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_docs_do_not_restore_old_gating_terms(self) -> None:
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
                    self.assertIn("不得向用户提问", text, "审查类技能不向用户提问")

    def test_command_declares_digital_employee_work_model(self) -> None:
        text = COMMAND.read_text(encoding="utf-8")
        for phrase in (
            "主动开工",
            "从需求做到交付",
            "等待用户说继续",
            "工作区外操作必须有用户请求或明确授权",
            "工作区内按任务需要直接执行",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_runtime_reminders_match(self) -> None:
        hook_match = REMINDER.search(HOOK.read_text(encoding="utf-8"))
        dsh_match = REMINDER.search(CONSTANTS.read_text(encoding="utf-8"))
        self.assertIsNotNone(hook_match, "未找到 Qoder 钩子提醒")
        self.assertIsNotNone(dsh_match, "未找到 DSH 提醒")
        reminder = hook_match.group(1)
        self.assertEqual(reminder, dsh_match.group(1), "Qoder 与 DSH 提醒不一致")
        for phrase in (
            "数字员工契约",
            "主动开工",
            "从需求做到交付",
            "等待用户说继续",
            "Goal 自动续跑",
            "工作区内按任务需要直接操作，工作区外操作必须有用户请求或明确授权",
            "创建类通用技能创建前先向用户提问澄清需求，审查类通用技能不提问",
            "真实平台限制",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, reminder)


if __name__ == "__main__":
    unittest.main()
