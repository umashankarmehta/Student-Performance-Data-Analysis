"""Student-level calculations and class performance insights."""
import pandas as pd
from .config import SUBJECT_COLUMNS, PASS_MARK, TOP_STUDENTS

def assign_grade(average: float) -> str:
    if average >= 90:
        return "A+"
    if average >= 80:
        return "A"
    if average >= 70:
        return "B"
    if average >= 60:
        return "C"
    if average >= 50:
        return "D"
    return "F"

def analyze_performance(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    result = df.copy()
    result["total"] = result[SUBJECT_COLUMNS].sum(axis=1)
    result["average"] = result[SUBJECT_COLUMNS].mean(axis=1).round(2)
    result["grade"] = result["average"].apply(assign_grade)
    result["status"] = result["average"].apply(lambda value: "Pass" if value >= PASS_MARK else "Needs Improvement")

    subject_averages = result[SUBJECT_COLUMNS].mean().round(2).to_dict()
    grade_counts = result["grade"].value_counts().reindex(
        ["A+", "A", "B", "C", "D", "F"], fill_value=0
    ).to_dict()
    top_students = result.nlargest(min(TOP_STUDENTS, len(result)), "average")[
        ["student_id", "student_name", "average", "grade"]
    ].to_dict("records")

    insights = {
        "student_count": int(len(result)),
        "class_average": round(float(result["average"].mean()), 2),
        "highest_average": round(float(result["average"].max()), 2),
        "lowest_average": round(float(result["average"].min()), 2),
        "pass_count": int((result["status"] == "Pass").sum()),
        "needs_improvement_count": int((result["status"] != "Pass").sum()),
        "pass_percentage": round(float((result["status"] == "Pass").mean() * 100), 2),
        "subject_averages": subject_averages,
        "grade_counts": grade_counts,
        "top_students": top_students,
    }
    return result, insights

def create_text_report(insights: dict, cleaning_stats: dict) -> str:
    lines = [
        "STUDENT PERFORMANCE ANALYSIS REPORT",
        "=" * 38,
        f"Students analyzed: {insights['student_count']}",
        f"Class average: {insights['class_average']}",
        f"Highest average: {insights['highest_average']}",
        f"Lowest average: {insights['lowest_average']}",
        f"Pass: {insights['pass_count']}",
        f"Needs improvement: {insights['needs_improvement_count']}",
        f"Pass percentage: {insights['pass_percentage']}%",
        "",
        "SUBJECT AVERAGES",
        "-" * 16,
    ]
    lines.extend(f"{subject.title()}: {average}" for subject, average in insights["subject_averages"].items())
    lines += ["", "GRADE DISTRIBUTION", "-" * 18]
    lines.extend(f"{grade}: {count}" for grade, count in insights["grade_counts"].items())
    lines += ["", "TOP STUDENTS", "-" * 12]
    lines.extend(
        f"{i}. {s['student_name']} (ID: {s['student_id']}) — {s['average']} — Grade {s['grade']}"
        for i, s in enumerate(insights["top_students"], start=1)
    )
    lines += [
        "",
        "DATA QUALITY",
        "-" * 12,
        f"Rows before cleaning: {cleaning_stats['initial_rows']}",
        f"Rows after cleaning: {cleaning_stats['final_rows']}",
        f"Duplicate IDs removed: {cleaning_stats['duplicates_removed']}",
        f"Missing-value strategy: {cleaning_stats['imputation_strategy']}",
        "Missing values before cleaning:",
    ]
    lines.extend(f"  {key}: {value}" for key, value in cleaning_stats["missing_values_before_cleaning"].items())
    return "\n".join(lines) + "\n"
