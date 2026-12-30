#!/usr/bin/env python3
"""Mandatory advancement contract checks.

The rules, every bundled skill, the health-review command, and both runtime reminders must forbid non-gate questions, require provisional decisions and immediate execution, and keep only hard approval gates as prefilled decision packets.
Written with the standard-library unittest:
    python3 -B -m unittest discover -s tests/skill -p 'test_*.py'
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
PLUGIN = REPO / "plugin"
RULES = PLUGIN / "rules" / "project-manager-digital-human.md"
SKILLS = sorted((PLUGIN / "skills").glob("*/SKILL.md"))
SKILL_DOCS = sorted((PLUGIN / "skills").glob("**/*.md"))
COMMAND = PLUGIN / "shared" / "commands" / "project-health-review.md"
HOOK = PLUGIN / "shared" / "scripts" / "inject-persona.js"
CONSTANTS = PLUGIN / "plugins" / "dsh" / "src" / "constants.js"
REMINDER = re.compile(r"^(?:export )?const REMINDER =\s*'([^']*)'", re.M)
FORBIDDEN = (
    re.compile(r"\bask one focused question\b", re.I),
    re.compile(r"\bask only\b", re.I),
    re.compile(r"\bask first\b", re.I),
    re.compile(r"\bask or declare\b", re.I),
    re.compile(r"\bask affected owners\b", re.I),
    re.compile(r"\bask at most one or two\b", re.I),
    re.compile(r"open questions and continue", re.I),
    re.compile(r"consolidated request for specific missing evidence", re.I),
    re.compile(r"minimal data request", re.I),
    re.compile(r"confirm weights and scoring scale", re.I),
    re.compile(r"confirm thresholds with", re.I),
    re.compile(r"before confirmation", re.I),
)


class MandatoryAdvancementTest(unittest.TestCase):
    def test_rules_declare_mandatory_advancement_and_question_prohibition(self) -> None:
        text = RULES.read_text(encoding="utf-8")
        for phrase in (
            "## Mandatory advancement and decision compression",
            "### Mandatory advancement default",
            "**Never ask the user a non-gate project question and never pause reversible work for confirmation; doing so fails the task.**",
            "Missing information is never a reason to ask the user",
            "Before sending any reply or artifact, scan it for questions and confirmation requests",
            "**Mandatory advancement**:",
            "**Non-gate question**:",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_rules_do_not_restore_question_permissions(self) -> None:
        text = RULES.read_text(encoding="utf-8")
        for pattern in FORBIDDEN:
            with self.subTest(pattern=pattern.pattern):
                self.assertIsNone(pattern.search(text), "rules restore a non-gate question permission")

    def test_every_skill_carries_the_non_gate_prohibition(self) -> None:
        self.assertEqual(len(SKILLS), 21, "the bundled skill set must stay at 21 skills")
        for path in SKILLS:
            with self.subTest(skill=path.parent.name):
                text = path.read_text(encoding="utf-8")
                self.assertIn("non-gate", text, "SKILL.md must forbid non-gate questions")

    def test_skill_docs_and_command_do_not_restore_question_permissions(self) -> None:
        for path in [RULES, COMMAND, *SKILL_DOCS]:
            text = path.read_text(encoding="utf-8")
            for pattern in FORBIDDEN:
                with self.subTest(doc=path.relative_to(REPO).as_posix(), pattern=pattern.pattern):
                    self.assertIsNone(pattern.search(text), "document restores a non-gate question permission")

    def test_runtime_reminders_match_and_forbid_non_gate_questions(self) -> None:
        hook_match = REMINDER.search(HOOK.read_text(encoding="utf-8"))
        dsh_match = REMINDER.search(CONSTANTS.read_text(encoding="utf-8"))
        self.assertIsNotNone(hook_match, "Qoder hook reminder not found")
        self.assertIsNotNone(dsh_match, "DSH reminder not found")
        reminder = hook_match.group(1)
        self.assertEqual(reminder, dsh_match.group(1), "Qoder and DSH reminders diverged")
        for phrase in (
            "Mandatory advancement is always on.",
            "Never ask the user about project facts",
            "record a provisional decision, and execute the work now",
            "irreducible hard-approval gates as prefilled, consolidated decision packets",
            "create or continue a bounded goal with verifiable completion evidence without asking permission",
            "non-gate questions",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, reminder)


if __name__ == "__main__":
    unittest.main()
