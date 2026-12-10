"""Analyze a sample student marks dataset and export summary reports."""

from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")  # Allows chart generation without opening a GUI window.
import matplotlib.pyplot as plt
import pandas as pd


PROJECT_DIR = Path(__file__).resolve().parents[1]
DATA_FILE = PROJECT_DIR / "data" / "students.csv"
OUTPUT_DIR = PROJECT_DIR / "outputs"
SUBJECTS = ["math", "science", "english", "computer"]
REQUIRED_COLUMNS = ["student_id", "name", "attendance", "study_hours", *SUBJECTS]


def load_data(file_path: Path) -> pd.DataFrame:
    """Load and validate the input CSV file."""
    if not file_path.exists():
        raise FileNotFoundError(f"Input file not found: {file_path}")

    data = pd.read_csv(file_path)
    missing_columns = [column for column in REQUIRED_COLUMNS if column not in data.columns]
    if missing_columns:
        raise ValueError("CSV is missing required columns: " + ", ".join(missing_columns))

    data = data[REQUIRED_COLUMNS].copy()
    data["student_id"] = data["student_id"].astype("string").str.strip()
    data["name"] = data["name"].astype("string").str.strip()
    data = data.dropna(subset=["student_id", "name"])
    data = data[(data["student_id"] != "") & (data["name"] != "")]

    numeric_columns = ["attendance", "study_hours", *SUBJECTS]
    for column in numeric_columns:
        data[column] = pd.to_numeric(data[column], errors="coerce")
        data[column] = data[column].fillna(data[column].mean())

    if data.empty:
        raise ValueError("No valid student records were found in the CSV file.")

    if data[SUBJECTS].isna().any().any():
        raise ValueError("At least one subject column has no usable numeric values.")

    # Keep marks and attendance within their expected range.
    for column in SUBJECTS + ["attendance"]:
        if not data[column].between(0, 100).all():
            raise ValueError(f"Values in '{column}' must be between 0 and 100.")
    if (data["study_hours"] < 0).any():
        raise ValueError("Study hours cannot be negative.")

    return data


def add_performance_columns(data: pd.DataFrame) -> pd.DataFrame:
    """Calculate totals, averages, pass status, and performance bands."""
    results = data.copy()
    results["total_marks"] = results[SUBJECTS].sum(axis=1)
    results["average_marks"] = results[SUBJECTS].mean(axis=1).round(2)
    results["result"] = results[SUBJECTS].ge(35).all(axis=1).map(
        {True: "Pass", False: "Needs Subject Improvement"}
    )
    results["performance_band"] = pd.cut(
        results["average_marks"],
        bins=[-float("inf"), 50, 70, 85, float("inf")],
        labels=["Needs Improvement", "Satisfactory", "Good", "Excellent"],
        right=False,
    ).astype("string")
    return results


def create_outputs(results: pd.DataFrame) -> None:
    """Write CSV/text summaries and charts to the outputs directory."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    results.to_csv(OUTPUT_DIR / "student_results.csv", index=False)

    subject_summary = results[SUBJECTS].agg(["mean", "min", "max"]).T
    subject_summary.columns = ["average_marks", "minimum_marks", "maximum_marks"]
    subject_summary = subject_summary.round(2)
    subject_summary.to_csv(OUTPUT_DIR / "subject_summary.csv")

    class_average = results["average_marks"].mean()
    pass_count = int((results["result"] == "Pass").sum())
    pass_rate = (pass_count / len(results)) * 100
    top_student = results.loc[results["average_marks"].idxmax()]

    summary_text = (
        "STUDENT PERFORMANCE - CLASS SUMMARY\n"
        "====================================\n"
        f"Number of students: {len(results)}\n"
        f"Class average: {class_average:.2f}%\n"
        f"Students passing all subjects: {pass_count}\n"
        f"Pass rate: {pass_rate:.2f}%\n"
        f"Top student in this dataset: {top_student['name']} "
        f"({top_student['average_marks']:.2f}%)\n"
        f"Average attendance: {results['attendance'].mean():.2f}%\n"
        f"Average study hours: {results['study_hours'].mean():.2f}\n"
        "\nNote: These results use fictional sample data and the grading rules in README.md.\n"
    )
    (OUTPUT_DIR / "class_summary.txt").write_text(summary_text, encoding="utf-8")

    # Chart 1: average marks by subject.
    subject_means = results[SUBJECTS].mean().sort_values(ascending=False)
    ax = subject_means.plot(kind="bar", figsize=(8, 5), title="Average Marks by Subject")
    ax.set_xlabel("Subject")
    ax.set_ylabel("Average marks (out of 100)")
    ax.set_ylim(0, 100)
    ax.grid(axis="y", alpha=0.25)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "subject_averages.png", dpi=150)
    plt.close()

    # Chart 2: relationship to explore, not proof of cause and effect.
    plt.figure(figsize=(8, 5))
    plt.scatter(results["study_hours"], results["average_marks"])
    plt.title("Study Hours vs. Average Marks")
    plt.xlabel("Study hours per day (reported)")
    plt.ylabel("Average marks (out of 100)")
    plt.grid(alpha=0.25)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "study_hours_vs_average.png", dpi=150)
    plt.close()


def main() -> int:
    try:
        data = load_data(DATA_FILE)
        results = add_performance_columns(data)
        create_outputs(results)
        print("Analysis completed successfully.")
        print(f"Students analyzed: {len(results)}")
        print(f"Class average: {results['average_marks'].mean():.2f}%")
        print(f"Reports and charts saved in: {OUTPUT_DIR}")
        return 0
    except (FileNotFoundError, ValueError, pd.errors.ParserError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
