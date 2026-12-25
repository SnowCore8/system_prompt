#!/usr/bin/env python3
"""skill-review 审计脚本的契约测试。

用标准库 unittest 与 Node 验证退出码、JSON 输出及结构问题检测：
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
SCRIPT = REPO / "plugin" / "skills" / "skill-review" / "scripts" / "audit-skill.mjs"
NODE = shutil.which("node")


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


@unittest.skipUnless(NODE, "需要 node")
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
                "用于演示审计脚本的能力。当需要验证结构、引用与脚本检查时使用；输出结果与缺口。不用于普通任务或业务实现。",
                "# 演示\n\n## 输入要求\n\n- 输入。\n\n## 执行步骤\n\n1. 执行。\n\n## 输出格式\n\n- 输出。\n\n## 边界与错误处理\n\n- 处理错误。\n\n## 参考资料\n\n- [guide.md](references/guide.md)\n- [audit.mjs](scripts/audit.mjs)\n",
                {
                    "references/guide.md": "# 指南\n",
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
                "太短",
                "# 缺少章节\n\n- [missing.md](references/missing.md)\n",
                {"README.md": "多余文件\n"},
            )
            code, data = self.run_audit(str(skill))
            self.assertEqual(code, 1)
            errors = " ".join(data["skills"][0]["errors"])
            warnings = " ".join(data["skills"][0]["warnings"])
            self.assertIn("缺少章节", warnings)
            self.assertIn("链接目标不存在", errors)
            self.assertIn("无关文件", errors)
            self.assertIn("description 少于", warnings)

    def test_detects_missing_frontmatter(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            skill = root / "wrong-name"
            skill.mkdir()
            (skill / "SKILL.md").write_text("# 没有 frontmatter\n", encoding="utf-8")
            code, data = self.run_audit(str(skill))
            self.assertEqual(code, 1)
            self.assertIn("frontmatter", data["skills"][0]["errors"][0])

    def test_detects_symlinks(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            skill = write_skill(
                root,
                "demo-skill",
                "用于演示审计脚本的软链检查能力。当需要验证结构、引用与脚本检查时使用；输出结果与缺口。不用于普通任务或业务实现。",
                "# 演示\n\n## 输入要求\n\n- 输入。\n\n## 执行步骤\n\n1. 执行。\n\n## 输出格式\n\n- 输出。\n\n## 边界与错误处理\n\n- 处理错误。\n",
            )
            target = root / "outside.md"
            target.write_text("外部文件\n", encoding="utf-8")
            try:
                os.symlink(target, skill / "linked.md")
            except OSError as error:
                self.skipTest(f"当前平台无法创建软链: {error}")
            code, data = self.run_audit(str(skill))
            self.assertEqual(code, 1)
            self.assertIn("不允许的软链", " ".join(data["skills"][0]["errors"]))


if __name__ == "__main__":
    unittest.main()
