import unittest
import pandas as pd
from src.analysis import assign_grade, analyze_performance
from src.config import SUBJECT_COLUMNS

class TestStudentAnalysis(unittest.TestCase):
    def test_grade_boundaries(self):
        self.assertEqual(assign_grade(95), "A+")
        self.assertEqual(assign_grade(85), "A")
        self.assertEqual(assign_grade(75), "B")
        self.assertEqual(assign_grade(65), "C")
        self.assertEqual(assign_grade(55), "D")
        self.assertEqual(assign_grade(45), "F")

    def test_average_and_grade(self):
        row = {"student_id": "1", "student_name": "Test Student"}
        row.update({subject: 80 for subject in SUBJECT_COLUMNS})
        results, insights = analyze_performance(pd.DataFrame([row]))
        self.assertEqual(results.loc[0, "average"], 80)
        self.assertEqual(results.loc[0, "grade"], "A")
        self.assertEqual(insights["student_count"], 1)

if __name__ == "__main__":
    unittest.main()
