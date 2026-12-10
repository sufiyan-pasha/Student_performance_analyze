# Student Performance Analysis using Python

A beginner-friendly data analysis project that studies student marks, attendance, study hours, and subject-wise performance using Python.

## Features
- Loads student records from a CSV file using pandas.
- Checks required columns and handles missing numeric values.
- Calculates total and average marks, pass/fail status, and performance bands.
- Summarizes subject averages and class-level statistics.
- Exports cleaned student results and summary tables as CSV files.
- Creates charts for subject averages and study hours vs. average marks.

## Technologies
- Python 3.10+
- pandas
- matplotlib

## Project structure
```text
Student-Performance-Analysis/
├── data/
│   └── students.csv
├── outputs/                 # Generated CSV reports and charts appear here
├── src/
│   └── analysis.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Run on Windows
1. Install Python 3.10 or newer.
2. Open Command Prompt in this project folder.
3. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```
4. Install packages:
   ```bash
   pip install -r requirements.txt
   ```
5. Run the analysis:
   ```bash
   python src/analysis.py
   ```

On macOS/Linux, activate with `source .venv/bin/activate`.

## Input data
`data/students.csv` is a small sample dataset created for this project. It is illustrative, not official school data. Each row represents one fictional student. Marks are out of 100 and attendance is a percentage.

You can replace the CSV with your own data, keeping these columns:
`student_id,name,attendance,study_hours,math,science,english,computer`

## Outputs
After running the script, the `outputs/` folder contains:
- `student_results.csv` — each student's calculated total, average, status, and performance band.
- `subject_summary.csv` — average, minimum, and maximum marks for each subject.
- `class_summary.txt` — overall class statistics.
- `subject_averages.png` — bar chart of average marks by subject.
- `study_hours_vs_average.png` — scatter plot of study hours against average marks.

## Analysis rules
- Maximum total marks: 400.
- Pass rule: a student passes when every subject mark is at least 35.
- Performance bands are based on average marks: Excellent (85+), Good (70–84.99), Satisfactory (50–69.99), Needs Improvement (below 50).
- Missing numeric values are filled with the corresponding subject/class column average. Rows with missing student IDs or names are excluded.

These are simple project assumptions, not official grading rules. Change them to match the grading policy of your institution.

## Limitations
- The sample dataset is small and fictional.
- Correlation or visual patterns do not prove that study hours cause higher marks.
- This project performs descriptive analysis; it does not predict exam results.

## Possible improvements
- Add a Streamlit dashboard.
- Add filters by class or semester.
- Import Excel files and generate PDF reports.
- Add unit tests and a larger, verified dataset.

## Author
Sufiyan Pasha
