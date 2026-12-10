import math
import subprocess
import sys
import unittest

sys.path.insert(0, ".")
from scripts.arbiter_score import evaluate_council


def scores(**overrides):
    values = {
        "viability": 8,
        "architecture": 8,
        "security_risk": 8,
        "execution_roi": 9,
        "user_value": 8,
        "longevity": 7,
    }
    values.update(overrides)
    return values


class ArbiterScoreTests(unittest.TestCase):
    def test_go_verdict(self):
        result = evaluate_council(scores())
        self.assertEqual(result["verdict"], "🟢 GO")
        self.assertEqual(result["survival_score"], 81)

    def test_security_fatal_flaw_blocks_go(self):
        result = evaluate_council(scores(security_risk=2))
        self.assertIn("security_risk", result["veto_triggers"])
        self.assertNotEqual(result["verdict"], "🟢 GO")

    def test_multiple_fatal_flaws_trigger_stop(self):
        result = evaluate_council(scores(viability=3, security_risk=3))
        self.assertEqual(result["verdict"], "🔴 VETO / STOP")

    def test_missing_score_is_rejected(self):
        incomplete = scores()
        del incomplete["architecture"]
        with self.assertRaisesRegex(ValueError, "Missing required scores"):
            evaluate_council(incomplete)

    def test_out_of_range_score_is_rejected(self):
        for invalid in (-1, 11, math.inf, math.nan):
            with self.subTest(invalid=invalid):
                with self.assertRaisesRegex(ValueError, "between 0 and 10"):
                    evaluate_council(scores(viability=invalid))

    def test_cli_requires_six_arguments(self):
        completed = subprocess.run(
            [sys.executable, "scripts/arbiter_score.py"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(completed.returncode, 1)
        self.assertIn("Usage:", completed.stderr)


if __name__ == "__main__":
    unittest.main()
