# Student Performance Data Analysis

A beginner-friendly Python project that loads student marks from CSV, validates and cleans the data, calculates averages and grades, highlights performance insights, and saves charts and a summary report.

## Features
- Load a CSV dataset with Pandas.
- Detect missing values and duplicate student records.
- Fill missing subject marks with the subject median (configurable).
- Calculate total, average, grade, and pass/fail status.
- Generate class-level and subject-level insights.
- Save cleaned data, a text summary, and charts (bar chart, grade distribution, subject averages).
- Read settings from `.env` (with safe defaults).

## Project structure
```text
student_performance_analysis/
├── data/
│   ├── raw/
│   │   └── students.csv
│   └── processed/              # generated output
├── outputs/
│   ├── charts/                 # generated PNG charts
│   └── reports/                # generated text report
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── data_loader.py
│   ├── analysis.py
│   ├── visualization.py
│   └── main.py
├── tests/
│   └── test_analysis.py
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 1. Requirements
- Python 3.10 or newer
- VS Code or Google Colab
- Internet connection for the first dependency installation

## 2. Setup in VS Code (Windows)
1. Extract the ZIP file.
2. Open the `student_performance_analysis` folder in VS Code.
3. Open Terminal → New Terminal.
4. Create a virtual environment:
   ```powershell
   py -m venv .venv
   ```
5. Activate it:
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```
   If PowerShell blocks activation, run this once in the current terminal:
   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   ```
   Then activate again.
6. Install dependencies:
   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```
7. Check that `.env` exists in the project root. It is already included. You can edit it if needed.
8. Run the application from the project root:
   ```powershell
   python -m src.main
   ```

## 3. Run in Google Colab
1. Upload and extract the ZIP in Colab, or upload the project folder to Google Drive.
2. Change directory to the extracted project root:
   ```python
   %cd /content/student_performance_analysis
   ```
3. Install dependencies:
   ```python
   !pip install -r requirements.txt
   ```
4. Run:
   ```python
   !python -m src.main
   ```
5. Download the generated `outputs/` and `data/processed/` folders if needed.

## 4. Input CSV format
The default file is `data/raw/students.csv`. Required columns:
- `student_id`
- `student_name`
- `math`
- `science`
- `english`
- `computer`

Each subject mark should be between 0 and 100. Empty subject cells are allowed and will be filled using that subject's median. Rows missing student ID or name are removed. Duplicate student IDs are reduced to the first record.

You can replace the sample CSV with your own data, keeping the same column names, or update `SUBJECT_COLUMNS` in `.env` and the source code.

## 5. Grade rules
| Average | Grade |
|---|---|
| 90–100 | A+ |
| 80–89.99 | A |
| 70–79.99 | B |
| 60–69.99 | C |
| 50–59.99 | D |
| Below 50 | F |

A student is marked `Pass` when their average is at least `PASS_MARK` (default 40). This is an overall-average rule, not a per-subject pass rule.

## 6. Output files
After a successful run:
- `data/processed/cleaned_student_results.csv`
- `outputs/reports/performance_summary.txt`
- `outputs/charts/student_averages.png`
- `outputs/charts/grade_distribution.png`
- `outputs/charts/subject_averages.png`

## 7. Configuration
Edit `.env`:
```env
DATA_FILE=data/raw/students.csv
PASS_MARK=40
MISSING_VALUE_STRATEGY=median
OUTPUT_DIR=outputs
PROCESSED_DIR=data/processed
```
`MISSING_VALUE_STRATEGY` supports `median`, `mean`, or `zero`.

## 8. Run tests
```powershell
python -m unittest discover -s tests -v
```

## 9. Troubleshooting
- **ModuleNotFoundError:** Activate `.venv`, then run `pip install -r requirements.txt`.
- **File not found:** Run the command from the project root, not from `src/`.
- **Invalid marks:** Marks outside 0–100 are treated as invalid and converted to missing before imputation.
- **No chart appears:** Charts are saved as PNG files in `outputs/charts/`; open them from VS Code Explorer.
- **Colab cannot find the file:** Confirm `%cd` points to the extracted project root.

## 10. GitHub
Initialize Git from the project root:
```bash
git init
git add .
git commit -m "Build student performance analysis project"
```
The `.gitignore` excludes virtual environments, caches, and generated outputs. Keep real secrets out of Git; this project does not need API keys or passwords.
