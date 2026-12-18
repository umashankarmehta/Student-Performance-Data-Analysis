"""Application entry point: python -m src.main"""
from .config import DATA_FILE, PROCESSED_DIR, REPORT_DIR, CHART_DIR
from .data_loader import load_and_clean_data
from .analysis import analyze_performance, create_text_report
from .visualization import create_charts

def main() -> None:
    print("\nStarting Student Performance Data Analysis...\n")
    clean_df, cleaning_stats = load_and_clean_data(DATA_FILE)
    results, insights = analyze_performance(clean_df)

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    csv_path = PROCESSED_DIR / "cleaned_student_results.csv"
    report_path = REPORT_DIR / "performance_summary.txt"
    results.to_csv(csv_path, index=False)

    report = create_text_report(insights, cleaning_stats)
    report_path.write_text(report, encoding="utf-8")
    charts = create_charts(results, CHART_DIR)

    print(report)
    print("FILES CREATED")
    print(f"- Cleaned results: {csv_path}")
    print(f"- Summary report: {report_path}")
    for chart in charts:
        print(f"- Chart: {chart}")
    print("\nAnalysis completed successfully.")

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"\nERROR: {exc}")
        raise
