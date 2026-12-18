"""CSV loading, validation, and cleaning."""
from pathlib import Path
import pandas as pd
from .config import SUBJECT_COLUMNS, MISSING_VALUE_STRATEGY

REQUIRED_COLUMNS = ["student_id", "student_name", *SUBJECT_COLUMNS]

def load_and_clean_data(file_path: Path) -> tuple[pd.DataFrame, dict]:
    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path}\nPlace students.csv in data/raw/ or update DATA_FILE in .env."
        )

    df = pd.read_csv(file_path)
    missing_columns = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing_columns:
        raise ValueError(f"CSV is missing required columns: {', '.join(missing_columns)}")

    df = df[REQUIRED_COLUMNS].copy()
    initial_rows = len(df)
    missing_before = df.isna().sum().to_dict()

    # Normalize text and remove rows without a usable student identity.
    df["student_name"] = df["student_name"].astype("string").str.strip()
    df["student_id"] = df["student_id"].astype("string").str.strip()
    df = df.dropna(subset=["student_id", "student_name"])
    df = df[(df["student_id"] != "") & (df["student_name"] != "")]

    # Convert marks to numeric. Values outside 0–100 are considered invalid.
    for subject in SUBJECT_COLUMNS:
        df[subject] = pd.to_numeric(df[subject], errors="coerce")
        df.loc[~df[subject].between(0, 100), subject] = pd.NA

    duplicates_removed = int(df.duplicated(subset=["student_id"]).sum())
    df = df.drop_duplicates(subset=["student_id"], keep="first").copy()

    strategy = MISSING_VALUE_STRATEGY
    if strategy not in {"median", "mean", "zero"}:
        raise ValueError("MISSING_VALUE_STRATEGY must be median, mean, or zero.")

    for subject in SUBJECT_COLUMNS:
        if df[subject].isna().any():
            if strategy == "median":
                fill_value = df[subject].median()
            elif strategy == "mean":
                fill_value = df[subject].mean()
            else:
                fill_value = 0
            # If an entire subject column is empty, use zero as a safe fallback.
            df[subject] = df[subject].fillna(0 if pd.isna(fill_value) else fill_value)

    df[SUBJECT_COLUMNS] = df[SUBJECT_COLUMNS].astype(float)
    stats = {
        "initial_rows": initial_rows,
        "final_rows": len(df),
        "identity_rows_removed": initial_rows - len(df) - duplicates_removed,
        "duplicates_removed": duplicates_removed,
        "missing_values_before_cleaning": missing_before,
        "missing_values_after_cleaning": df.isna().sum().to_dict(),
        "imputation_strategy": strategy,
    }
    return df.reset_index(drop=True), stats
