#!/usr/bin/env python3
"""Contract tests for the earned-value management script.

Verified with the standard-library unittest and Node: exit codes, JSON output, formulas, unavailable metrics, and input validation:
    python3 -B -m unittest discover -s tests/skill -p 'test_*.py'
"""

from __future__ import annotations

import json
import shutil
import subprocess
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SCRIPT = REPO / "plugin" / "skills" / "pm-cost-estimation" / "scripts" / "evm.mjs"
NODE = shutil.which("node")
EAC_ASSUMPTION = "BAC / CPI; assumes current cost efficiency continues"


@unittest.skipUnless(NODE, "node is required")
class EvmScriptTest(unittest.TestCase):
    def run_evm(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [NODE, str(SCRIPT), *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )

    def run_json(self, *args: str) -> dict:
        completed = self.run_evm(*args)
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(completed.stderr, "")
        return json.loads(completed.stdout)

    def test_behind_schedule_and_over_budget_metrics(self) -> None:
        data = self.run_json("--pv", "100", "--ev", "90", "--ac", "95", "--bac", "200")
        self.assertEqual(data["inputs"], {"pv": 100, "ev": 90, "ac": 95, "bac": 200})
        self.assertEqual(data["sv"], -10)
        self.assertEqual(data["cv"], -5)
        self.assertEqual(data["spi"], 0.9)
        self.assertEqual(data["cpi"], 0.95)
        self.assertEqual(data["eac"], 211.11)
        self.assertEqual(data["etc"], 116.11)
        self.assertEqual(data["vac"], -11.11)
        self.assertEqual(data["tcpi"], 1.05)
        self.assertEqual(data["percentComplete"], 45)
        self.assertEqual(data["scheduleStatus"], "behind")
        self.assertEqual(data["costStatus"], "over")
        self.assertEqual(data["eacAssumption"], EAC_ASSUMPTION)

    def test_ahead_and_under_budget_metrics_with_equals_syntax(self) -> None:
        data = self.run_json("--pv=100", "--ev=120", "--ac=110", "--bac=200")
        self.assertEqual(data["sv"], 20)
        self.assertEqual(data["cv"], 10)
        self.assertEqual(data["spi"], 1.2)
        self.assertEqual(data["cpi"], 1.09)
        self.assertEqual(data["eac"], 183.33)
        self.assertEqual(data["etc"], 73.33)
        self.assertEqual(data["vac"], 16.67)
        self.assertEqual(data["tcpi"], 0.89)
        self.assertEqual(data["percentComplete"], 60)
        self.assertEqual(data["scheduleStatus"], "ahead")
        self.assertEqual(data["costStatus"], "under")

    def test_on_plan_and_on_budget_boundaries(self) -> None:
        data = self.run_json("--pv", "50", "--ev", "50", "--ac", "50", "--bac", "100")
        self.assertEqual(data["sv"], 0)
        self.assertEqual(data["cv"], 0)
        self.assertEqual(data["spi"], 1)
        self.assertEqual(data["cpi"], 1)
        self.assertEqual(data["eac"], 100)
        self.assertEqual(data["etc"], 50)
        self.assertEqual(data["vac"], 0)
        self.assertEqual(data["tcpi"], 1)
        self.assertEqual(data["percentComplete"], 50)
        self.assertEqual(data["scheduleStatus"], "on_plan")
        self.assertEqual(data["costStatus"], "on_budget")

    def test_zero_denominators_and_exhausted_budget_produce_nulls(self) -> None:
        zero = self.run_json("--pv", "0", "--ev", "10", "--ac", "0", "--bac", "100")
        for field in ("spi", "cpi", "eac", "etc", "vac"):
            self.assertIsNone(zero[field], field)
        self.assertEqual(zero["tcpi"], 0.9)
        self.assertEqual(zero["percentComplete"], 10)
        self.assertEqual(zero["scheduleStatus"], "ahead")
        self.assertEqual(zero["costStatus"], "under")

        exhausted = self.run_json("--pv", "50", "--ev", "20", "--ac", "120", "--bac", "100")
        self.assertIsNone(exhausted["tcpi"])
        self.assertEqual(exhausted["eac"], 600)
        self.assertEqual(exhausted["etc"], 480)
        self.assertEqual(exhausted["vac"], -500)
        self.assertEqual(exhausted["percentComplete"], 20)
        self.assertEqual(exhausted["costStatus"], "over")

    def test_module_exports_calculate_evm(self) -> None:
        script = (
            "const mod = await import(process.argv[1]);"
            "const result = mod.calculateEvm({ pv: '100', ev: 90, ac: 95, bac: 200 });"
            "console.log(JSON.stringify(result));"
        )
        completed = subprocess.run(
            [NODE, "--input-type=module", "--eval", script, SCRIPT.as_uri()],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(json.loads(completed.stdout)["cpi"], 0.95)

    def test_help_prints_usage_to_stdout(self) -> None:
        completed = self.run_evm("--help")
        self.assertEqual(completed.returncode, 0)
        self.assertIn("Usage", completed.stdout)
        self.assertEqual(completed.stderr, "")

    def test_missing_arguments_exit_2_with_stderr(self) -> None:
        completed = self.run_evm("--pv", "100")
        self.assertEqual(completed.returncode, 2)
        self.assertEqual(completed.stdout, "")
        self.assertIn("missing required option", completed.stderr)
        self.assertIn("Usage", completed.stderr)
        empty = self.run_evm()
        self.assertEqual(empty.returncode, 2)
        self.assertEqual(empty.stdout, "")
        self.assertIn("Usage", empty.stderr)

    def test_invalid_values_exit_2_with_stderr(self) -> None:
        cases = (
            (("--pv", "nope", "--ev", "1", "--ac", "1", "--bac", "1"), "pv must be a non-negative finite number"),
            (("--pv", "-1", "--ev", "1", "--ac", "1", "--bac", "1"), "pv must be a non-negative finite number"),
            (("--pv", "1", "--ev", "1", "--ac", "1", "--bac", "0"), "bac must be greater than zero"),
        )
        for args, message in cases:
            with self.subTest(args=args):
                completed = self.run_evm(*args)
                self.assertEqual(completed.returncode, 2)
                self.assertEqual(completed.stdout, "")
                self.assertIn(message, completed.stderr)
        # A missing option value is rejected rather than consuming the next flag.
        completed = self.run_evm("--pv", "--ev", "1", "--ac", "1", "--bac", "1")
        self.assertEqual(completed.returncode, 2)
        self.assertEqual(completed.stdout, "")
        self.assertIn("missing value for --pv", completed.stderr)

    def test_unknown_option_and_unexpected_argument_exit_2(self) -> None:
        unknown = self.run_evm("--pv", "1", "--ev", "1", "--ac", "1", "--bac", "1", "--extra", "2")
        self.assertEqual(unknown.returncode, 2)
        self.assertEqual(unknown.stdout, "")
        self.assertIn("unknown option: --extra", unknown.stderr)
        positional = self.run_evm("100", "--pv", "1", "--ev", "1", "--ac", "1", "--bac", "1")
        self.assertEqual(positional.returncode, 2)
        self.assertEqual(positional.stdout, "")
        self.assertIn("unexpected argument: 100", positional.stderr)


if __name__ == "__main__":
    unittest.main()
