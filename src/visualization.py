"""Save charts for the student performance report."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")  # Allows chart generation in terminals and headless environments.
import matplotlib.pyplot as plt
import pandas as pd
from .config import SUBJECT_COLUMNS, CHART_DPI

def create_charts(results: pd.DataFrame, chart_dir: Path) -> list[Path]:
    chart_dir.mkdir(parents=True, exist_ok=True)
    created = []

    # Average marks by student.
    ordered = results.sort_values("average", ascending=False)
    fig, ax = plt.subplots(figsize=(11, 6))
    ax.bar(ordered["student_name"], ordered["average"])
    ax.set_title("Student Average Marks")
    ax.set_xlabel("Student")
    ax.set_ylabel("Average (out of 100)")
    ax.set_ylim(0, 100)
    ax.tick_params(axis="x", rotation=45)
    fig.tight_layout()
    path = chart_dir / "student_averages.png"
    fig.savefig(path, dpi=CHART_DPI)
    plt.close(fig)
    created.append(path)

    # Grade distribution.
    grade_order = ["A+", "A", "B", "C", "D", "F"]
    grade_counts = results["grade"].value_counts().reindex(grade_order, fill_value=0)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(grade_counts.index, grade_counts.values)
    ax.set_title("Grade Distribution")
    ax.set_xlabel("Grade")
    ax.set_ylabel("Number of Students")
    fig.tight_layout()
    path = chart_dir / "grade_distribution.png"
    fig.savefig(path, dpi=CHART_DPI)
    plt.close(fig)
    created.append(path)

    # Subject averages.
    averages = results[SUBJECT_COLUMNS].mean().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(averages.index.str.title(), averages.values)
    ax.set_title("Average Marks by Subject")
    ax.set_xlabel("Subject")
    ax.set_ylabel("Average (out of 100)")
    ax.set_ylim(0, 100)
    fig.tight_layout()
    path = chart_dir / "subject_averages.png"
    fig.savefig(path, dpi=CHART_DPI)
    plt.close(fig)
    created.append(path)

    return created
