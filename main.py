"""
Student Performance Data Analysis
Run this file in Google Colab or VS Code.
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

DATA_FILE = Path("students.csv")
OUTPUT_DIR = Path("output")
SUBJECTS = ["Math", "Science", "English", "Computer"]

def grade_from_average(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    return "F"

def main():
    OUTPUT_DIR.mkdir(exist_ok=True)

    if not DATA_FILE.exists():
        print("Error: students.csv must be in the same folder as main.py.")
        return

    df = pd.read_csv(DATA_FILE)

    print("\n===== STUDENT DATA =====")
    print(df.to_string(index=False))

    print("\n===== MISSING VALUES BEFORE CLEANING =====")
    print(df[SUBJECTS].isnull().sum())

    # Replace missing marks with the average for that subject.
    for subject in SUBJECTS:
        df[subject] = df[subject].fillna(df[subject].mean())

    df["Total"] = df[SUBJECTS].sum(axis=1)
    df["Average"] = np.round(df[SUBJECTS].mean(axis=1), 2)
    df["Grade"] = df["Average"].apply(grade_from_average)

    print("\n===== STUDENT RESULTS =====")
    print(df[["Student_ID", "Name", "Total", "Average", "Grade"]].to_string(index=False))

    subject_averages = df[SUBJECTS].mean().round(2)
    class_average = round(df["Average"].mean(), 2)
    topper = df.loc[df["Average"].idxmax()]

    print("\n===== PERFORMANCE SUMMARY =====")
    print(f"Class average: {class_average}%")
    print(f"Top performer: {topper['Name']} ({topper['Average']}%)")
    print("\nAverage marks by subject:")
    print(subject_averages.to_string())

    # Chart 1: Average marks by subject
    plt.figure(figsize=(9, 5))
    plt.bar(subject_averages.index, subject_averages.values)
    plt.title("Average Marks by Subject")
    plt.xlabel("Subjects")
    plt.ylabel("Average Marks")
    plt.ylim(0, 100)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "subject_averages.png")
    plt.show()
    plt.close()

    # Chart 2: Average performance by student
    plt.figure(figsize=(10, 5))
    plt.bar(df["Name"], df["Average"])
    plt.title("Student Average Performance")
    plt.xlabel("Students")
    plt.ylabel("Average Marks")
    plt.ylim(0, 100)
    plt.xticks(rotation=35, ha="right")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "student_performance.png")
    plt.show()
    plt.close()

    # Chart 3: Grade distribution
    grade_counts = df["Grade"].value_counts().sort_index()
    plt.figure(figsize=(7, 5))
    plt.bar(grade_counts.index, grade_counts.values)
    plt.title("Grade Distribution")
    plt.xlabel("Grades")
    plt.ylabel("Number of Students")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "grade_distribution.png")
    plt.show()
    plt.close()

    df.to_csv(OUTPUT_DIR / "analyzed_student_results.csv", index=False)

    summary = (
        "STUDENT PERFORMANCE ANALYSIS\n"
        f"Number of students: {len(df)}\n"
        f"Class average: {class_average}%\n"
        f"Top performer: {topper['Name']} ({topper['Average']}%)\n\n"
        "Average marks by subject:\n"
        f"{subject_averages.to_string()}\n\n"
        "Missing marks were replaced with the average mark for that subject.\n"
        "Grades: A+ (90-100), A (80-89.99), B (70-79.99), "
        "C (60-69.99), D (50-59.99), F (below 50).\n"
    )
    (OUTPUT_DIR / "summary.txt").write_text(summary, encoding="utf-8")

    print("\nProject completed. Check the output folder for charts and results.")

if __name__ == "__main__":
    main()
