#!/usr/bin/env python3
"""Contract tests for the user-skill-review audit script.

Verified with the standard-library unittest and Node: exit codes, JSON output, and structure problem detection:
    python3 -B -m unittest discover -s tests/skill -p 'test_*.py'
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SCRIPT = REPO / "plugin" / "skills" / "user-skill-review" / "scripts" / "audit-skill.mjs"
NODE = shutil.which("node")
VALID_DESCRIPTION = "Used to demonstrate the audit script's capabilities. Load when validating structure, references, and script checks; outputs results and gaps. Not used for ordinary tasks or business implementation."
VALID_BODY = (
    "# Demo\n\n## Input requirements\n\n- Input.\n\n## Execution steps\n\n1. Execute.\n\n"
    "## Output format\n\n- Output.\n\n## Boundaries and error handling\n\n- Handle errors.\n\n"
    "## References\n\n- [guide.md](references/guide.md)\n"
)


def write_skill(root: Path, name: str, description: str, body: str = "", extra: dict[str, str] | None = None) -> Path:
    skill = root / name
    skill.mkdir(parents=True)
    (skill / "SKILL.md").write_text(
        f"---\nname: {name}\ndescription: {description}\n---\n\n{body}\n",
        encoding="utf-8",
    )
    for relative, content in (extra or {}).items():
        target = skill / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
    return skill


@unittest.skipUnless(NODE, "node is required")
class SkillAuditScriptTest(unittest.TestCase):
    def run_audit(self, *args: str) -> tuple[int, dict]:
        completed = subprocess.run(
            [NODE, str(SCRIPT), *args, "--json"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        return completed.returncode, json.loads(completed.stdout)

    def test_valid_skill_passes_strict(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            skill = write_skill(
                Path(tmp),
                "demo-skill",
                "Used to demonstrate the audit script's capabilities. Load when validating structure, references, and script checks; outputs results and gaps. Not used for ordinary tasks or business implementation.",
                "# Demo\n\n## Input requirements\n\n- Input.\n\n## Execution steps\n\n1. Execute.\n\n## Output format\n\n- Output.\n\n## Boundaries and error handling\n\n- Handle errors.\n\n## References\n\n- [guide.md](references/guide.md)\n- [audit.mjs](scripts/audit.mjs)\n",
                {
                    "references/guide.md": "# Guide\n",
                    "scripts/audit.mjs": "#!/usr/bin/env node\n",
                },
            )
            script = skill / "scripts" / "audit.mjs"
            script.chmod(0o755)
            code, data = self.run_audit(str(skill), "--strict")
            self.assertEqual(code, 0, data)
            self.assertEqual(data["summary"]["errors"], 0)
            self.assertEqual(data["summary"]["warnings"], 0)
            self.assertTrue(data["skills"][0]["ok"])

    def test_detects_structure_links_and_extra_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            skill = write_skill(
                Path(tmp),
                "bad-skill",
                "Too short",
                "# Missing sections\n\n- [missing.md](references/missing.md)\n",
                {"README.md": "Extra file\n"},
            )
            code, data = self.run_audit(str(skill))
            self.assertEqual(code, 1)
            errors = " ".join(data["skills"][0]["errors"])
            warnings = " ".join(data["skills"][0]["warnings"])
            self.assertIn("Missing section", warnings)
            self.assertIn("Link target does not exist", errors)
            self.assertIn("unrelated file", errors)
            self.assertIn("description is below", warnings)

    def test_detects_missing_frontmatter(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            skill = root / "wrong-name"
            skill.mkdir()
            (skill / "SKILL.md").write_text("# No frontmatter\n", encoding="utf-8")
            code, data = self.run_audit(str(skill))
            self.assertEqual(code, 1)
            self.assertIn("frontmatter", data["skills"][0]["errors"][0])

    def test_line_count_excludes_trailing_newline(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            skill = write_skill(
                Path(tmp),
                "demo-skill",
                VALID_DESCRIPTION,
                VALID_BODY,
                {"references/guide.md": "# Guide\n"},
            )
            expected = len((skill / "SKILL.md").read_text(encoding="utf-8").splitlines())
            code, data = self.run_audit(str(skill))
            self.assertEqual(code, 0, data)
            self.assertEqual(data["skills"][0]["stats"]["lines"], expected)

    def test_detects_symlinks(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            skill = write_skill(
                root,
                "demo-skill",
                "Used to demonstrate the audit script's symlink check capability. Load when validating structure, references, and script checks; outputs results and gaps. Not used for ordinary tasks or business implementation.",
                "# Demo\n\n## Input requirements\n\n- Input.\n\n## Execution steps\n\n1. Execute.\n\n## Output format\n\n- Output.\n\n## Boundaries and error handling\n\n- Handle errors.\n",
            )
            target = root / "outside.md"
            target.write_text("External file\n", encoding="utf-8")
            try:
                os.symlink(target, skill / "linked.md")
            except OSError as error:
                self.skipTest(f"cannot create symlink on this platform: {error}")
            code, data = self.run_audit(str(skill))
            self.assertEqual(code, 1)
            self.assertIn("Symlink not allowed", " ".join(data["skills"][0]["errors"]))

    def test_detects_arbitrary_root_entries_and_empty_dirs(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            skill = write_skill(
                Path(tmp),
                "extra-skill",
                VALID_DESCRIPTION,
                VALID_BODY,
                {
                    "references/guide.md": "# Guide\n",
                    "notes.txt": "Extra file\n",
                    "notes/keep.txt": "Extra directory\n",
                },
            )
            (skill / "assets" / "empty").mkdir(parents=True)
            code, data = self.run_audit(str(skill))
            self.assertEqual(code, 1)
            errors = " ".join(data["skills"][0]["errors"])
            self.assertIn("unrelated file: notes.txt", errors)
            self.assertIn("unrelated directory: notes", errors)
            self.assertIn("Empty directory exists: assets/empty", errors)

    def test_detects_broken_reference_links(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            write_skill(
                Path(tmp),
                "demo-skill",
                VALID_DESCRIPTION,
                VALID_BODY,
                {"references/guide.md": "# Guide\n\n[Missing](missing.md)\n"},
            )
            code, data = self.run_audit(str(Path(tmp) / "demo-skill"))
            self.assertEqual(code, 1)
            self.assertIn(
                "references/guide.md: Link target does not exist: missing.md",
                " ".join(data["skills"][0]["errors"]),
            )

    def test_detects_markdown_todo_outside_code(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            write_skill(
                Path(tmp),
                "demo-skill",
                VALID_DESCRIPTION,
                VALID_BODY,
                {"references/guide.md": "# Guide\n\nTODO: add explanation\n"},
            )
            code, data = self.run_audit(str(Path(tmp) / "demo-skill"), "--strict")
            self.assertEqual(code, 1)
            self.assertIn(
                "Unfinished TODO/FIXME marker: references/guide.md",
                " ".join(data["skills"][0]["warnings"]),
            )

    def test_ignores_markdown_todo_in_code_examples(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            write_skill(
                Path(tmp),
                "demo-skill",
                VALID_DESCRIPTION,
                VALID_BODY,
                {
                    "references/guide.md": "# Guide\n\n`// TODO(owner): example`\n\n```js\n// FIXME: example\n```\n",
                },
            )
            code, data = self.run_audit(str(Path(tmp) / "demo-skill"), "--strict")
            self.assertEqual(code, 0, data)
            self.assertEqual(data["summary"]["warnings"], 0)

    def test_restored_skill_and_prompt_skills_pass_strict(self) -> None:
        skills_root = REPO / "plugin" / "skills"
        targets = [
            str(skills_root / name)
            for name in (
                "user-skill-creator",
                "user-skill-review",
                "user-prompt-creator",
                "user-prompt-review",
            )
        ]
        code, data = self.run_audit(*targets, "--strict")
        self.assertEqual(code, 0, data)
        self.assertEqual(data["summary"]["passed"], 4)
        self.assertEqual(data["summary"]["errors"], 0)
        self.assertEqual(data["summary"]["warnings"], 0)

    def test_missing_args_uses_stderr(self) -> None:
        completed = subprocess.run(
            [NODE, str(SCRIPT)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(completed.returncode, 2)
        self.assertEqual(completed.stdout, "")
        self.assertIn("Usage", completed.stderr)
        helped = subprocess.run(
            [NODE, str(SCRIPT), "--help"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(helped.returncode, 0)
        self.assertIn("Usage", helped.stdout)
        self.assertEqual(helped.stderr, "")


if __name__ == "__main__":
    unittest.main()
