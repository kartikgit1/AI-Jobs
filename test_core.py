import unittest
from src.core import extract_skills, match_job, audit_achievements, star_outline

class CareerLensTests(unittest.TestCase):
    def test_skill_extraction(self):
        skills = extract_skills("Used Python, SQL and Power BI for data analysis.")
        flat = {x for values in skills.values() for x in values}
        self.assertTrue({"python", "sql", "power bi"}.issubset(flat))

    def test_match_score_bounds(self):
        result = match_job("Python SQL analytics", "Python SQL analyst")
        self.assertGreaterEqual(result["score"], 0)
        self.assertLessEqual(result["score"], 100)

    def test_audit_flags_missing_metric(self):
        result = audit_achievements("Developed a dashboard to monitor sales performance across regional teams")
        self.assertTrue(result)
        self.assertEqual(result[0]["status"], "Review evidence")

    def test_star_has_four_parts(self):
        self.assertEqual(set(star_outline("Built a reporting dashboard")), {"Situation", "Task", "Action", "Result"})

if __name__ == "__main__":
    unittest.main()
