import os
import sys
import tempfile
import unittest
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))

import risk_register as rr  # noqa: E402
import velocity_report as vr  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(HERE))


def write_tmp(text: str) -> str:
    fh = tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, encoding="utf-8")
    fh.write(text)
    fh.close()
    return fh.name


class VelocityTests(unittest.TestCase):
    def test_forecast_rounds_up(self):
        self.assertEqual(vr.forecast_sprints(100, 25), 4)
        self.assertEqual(vr.forecast_sprints(101, 25), 5)

    def test_zero_velocity_cannot_forecast(self):
        self.assertIsNone(vr.forecast_sprints(50, 0))

    def test_sample_file_report(self):
        sprints = vr.load_sprints(os.path.join(ROOT, "examples", "sample-sprints.csv"))
        text = vr.build_report(sprints, 3, backlog=100)
        # last 3 completed: 26, 24, 27 -> mean 25.7
        self.assertIn("Average velocity: 25.7", text)
        self.assertIn("4 Sprint(s)", text)

    def test_bad_number_rejected(self):
        path = write_tmp("sprint,committed,completed\nS1,10,abc\n")
        with self.assertRaises(ValueError):
            vr.load_sprints(path)

    def test_missing_column_rejected(self):
        path = write_tmp("sprint,committed\nS1,10\n")
        with self.assertRaises(ValueError):
            vr.load_sprints(path)

    def test_zero_committed_has_no_rate(self):
        self.assertIsNone(vr.Sprint("S", 0, 5).completion_rate)

    def test_cli_returns_2_on_missing_file(self):
        self.assertEqual(vr.main(["/nonexistent.csv"]), 2)


class RiskTests(unittest.TestCase):
    def test_rating_boundaries(self):
        self.assertEqual(rr.rating(4), "Low")
        self.assertEqual(rr.rating(5), "Medium")
        self.assertEqual(rr.rating(10), "High")
        self.assertEqual(rr.rating(17), "Critical")

    def test_template_has_no_risks(self):
        risks = rr.load_risks(os.path.join(ROOT, "risk-management", "risk-register-template.csv"))
        self.assertEqual(risks, [])

    def test_overdue_detection(self):
        risks = rr.load_risks(os.path.join(ROOT, "examples", "sample-risk-register.csv"))
        _, overdue = rr.build_report(risks, date(2026, 6, 1))
        # R1 (05-01) and R5 (05-20) overdue; R4 closed so ignored; R2, R3 in the future
        self.assertEqual(overdue, 2)

    def test_closed_risk_never_overdue(self):
        risks = rr.load_risks(os.path.join(ROOT, "examples", "sample-risk-register.csv"))
        closed = [r for r in risks if r.id == "R4"][0]
        self.assertFalse(closed.overdue(date(2030, 1, 1)))

    def test_open_risk_without_date_is_flagged(self):
        path = write_tmp(
            "id,description,probability,impact,owner,mitigation,status,review_date\n"
            "R1,x,2,2,A,m,open,\n"
        )
        risks = rr.load_risks(path)
        self.assertTrue(risks[0].overdue(date(2026, 1, 1)))

    def test_highest_score_first(self):
        # R5 scores 16, R1 scores 15: R5 must come first; closed R4 goes last.
        risks = rr.load_risks(os.path.join(ROOT, "examples", "sample-risk-register.csv"))
        text, _ = rr.build_report(risks, date(2026, 1, 1))
        rows = [l for l in text.splitlines() if l[:1] == "R"]
        self.assertEqual(rows[0].split()[0], "R5")
        self.assertEqual(rows[-1].split()[0], "R4")  # closed goes last

    def test_invalid_scale_rejected(self):
        path = write_tmp(
            "id,description,probability,impact,owner,mitigation,status,review_date\n"
            "R1,x,9,2,A,m,open,2026-01-01\n"
        )
        with self.assertRaises(ValueError):
            rr.load_risks(path)

    def test_bad_date_rejected(self):
        path = write_tmp(
            "id,description,probability,impact,owner,mitigation,status,review_date\n"
            "R1,x,2,2,A,m,open,01/02/2026\n"
        )
        with self.assertRaises(ValueError):
            rr.load_risks(path)

    def test_strict_exit_code(self):
        sample = os.path.join(ROOT, "examples", "sample-risk-register.csv")
        self.assertEqual(rr.main([sample, "--today", "2026-06-01", "--strict"]), 1)
        self.assertEqual(rr.main([sample, "--today", "2026-06-01"]), 0)
        self.assertEqual(rr.main([sample, "--today", "2026-01-01", "--strict"]), 0)


if __name__ == "__main__":
    unittest.main()
