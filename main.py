"""
Student Performance Analysis & Report Card Generator
Beginner-friendly Python project using Pandas, NumPy, Matplotlib and Seaborn.

Dataset expected:
dataset/StudentsPerformance.csv

The Kaggle dataset does not contain student names or IDs, so this project
creates simple IDs (STU001, STU002, ...) based on row order.
"""

from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------- PROJECT SETTINGS --------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "dataset" / "StudentsPerformance.csv"
OUTPUT_DIR = BASE_DIR / "output"

SUBJECTS = ["math score", "reading score", "writing score"]
PASS_MARKS = 40


# -------------------- LOAD AND PREPARE DATA --------------------

def load_data():
    """Read the Kaggle CSV file and prepare useful columns."""
    if not DATA_FILE.exists():
        print("\nDataset not found!")
        print(f"Please put StudentsPerformance.csv here:\n{DATA_FILE}")
        return None

    data = pd.read_csv(DATA_FILE)

    required_columns = [
        "gender", "race/ethnicity", "parental level of education",
        "lunch", "test preparation course",
        "math score", "reading score", "writing score"
    ]

    missing_columns = [col for col in required_columns if col not in data.columns]
    if missing_columns:
        print("The CSV does not look like the expected Kaggle dataset.")
        print("Missing columns:", missing_columns)
        return None

    # Convert marks to numeric values and remove rows with missing marks.
    for subject in SUBJECTS:
        data[subject] = pd.to_numeric(data[subject], errors="coerce")

    data = data.dropna(subset=SUBJECTS).copy()
    data["student_id"] = [f"STU{i:03d}" for i in range(1, len(data) + 1)]
    data["average"] = data[SUBJECTS].mean(axis=1).round(2)
    data["percentage"] = data["average"].round(2)
    data["grade"] = data["average"].apply(assign_grade)
    data["result"] = np.where((data[SUBJECTS] >= PASS_MARKS).all(axis=1), "Pass", "Needs Improvement")

    return data


def assign_grade(average):
    """Assign a grade based on the student's average marks."""
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    return "F"


# -------------------- BASIC DATA ANALYSIS --------------------

def show_overview(data):
    print("\n" + "=" * 55)
    print("             STUDENT PERFORMANCE OVERVIEW")
    print("=" * 55)
    print(f"Total students: {len(data)}")
    print(f"Overall average: {data['average'].mean():.2f}%")
    print(f"Highest average: {data['average'].max():.2f}%")
    print(f"Lowest average: {data['average'].min():.2f}%")
    print(f"Students passing all subjects: {(data['result'] == 'Pass').sum()}")
    print(f"Students needing improvement: {(data['result'] != 'Pass').sum()}")

    print("\nSubject-wise average marks:")
    for subject in SUBJECTS:
        print(f"{subject.title():<18}: {data[subject].mean():.2f}")

    print("\nTop 10 students:")
    top_students = data.nlargest(10, "average")
    print(top_students[["student_id", "gender"] + SUBJECTS + ["average", "grade"]].to_string(index=False))

    print("\nGrade distribution:")
    print(data["grade"].value_counts().sort_index().to_string())


def save_analysis(data):
    OUTPUT_DIR.mkdir(exist_ok=True)
    summary = pd.DataFrame({
        "Subject": [s.title() for s in SUBJECTS],
        "Average Marks": [round(data[s].mean(), 2) for s in SUBJECTS],
        "Highest Marks": [data[s].max() for s in SUBJECTS],
        "Lowest Marks": [data[s].min() for s in SUBJECTS]
    })
    summary.to_csv(OUTPUT_DIR / "subject_summary.csv", index=False)
    data.to_csv(OUTPUT_DIR / "student_analysis.csv", index=False)
    print("\nAnalysis saved in the output folder.")


# -------------------- DATA VISUALISATION --------------------

def create_graphs(data):
    OUTPUT_DIR.mkdir(exist_ok=True)
    sns.set_theme(style="whitegrid")

    # 1. Average marks in each subject
    averages = data[SUBJECTS].mean()
    plt.figure(figsize=(8, 5))
    sns.barplot(x=[s.title() for s in SUBJECTS], y=averages.values)
    plt.title("Average Marks by Subject")
    plt.xlabel("Subject")
    plt.ylabel("Average Marks")
    plt.ylim(0, 100)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "subject_averages.png")
    plt.close()

    # 2. Distribution of student grades
    grade_order = ["A+", "A", "B", "C", "D", "F"]
    grade_counts = data["grade"].value_counts().reindex(grade_order, fill_value=0)
    plt.figure(figsize=(8, 5))
    sns.barplot(x=grade_counts.index, y=grade_counts.values)
    plt.title("Student Grade Distribution")
    plt.xlabel("Grade")
    plt.ylabel("Number of Students")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "grade_distribution.png")
    plt.close()

    # 3. Marks distribution across subjects
    marks = data[SUBJECTS].melt(var_name="Subject", value_name="Marks")
    plt.figure(figsize=(8, 5))
    sns.boxplot(data=marks, x="Subject", y="Marks")
    plt.title("Marks Distribution by Subject")
    plt.xlabel("Subject")
    plt.ylabel("Marks")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "marks_distribution.png")
    plt.close()

    # 4. Average marks by gender
    gender_average = data.groupby("gender")[SUBJECTS].mean().reset_index()
    gender_average = gender_average.melt(id_vars="gender", var_name="Subject", value_name="Average Marks")
    plt.figure(figsize=(9, 5))
    sns.barplot(data=gender_average, x="Subject", y="Average Marks", hue="gender")
    plt.title("Average Subject Marks by Gender")
    plt.xlabel("Subject")
    plt.ylabel("Average Marks")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "gender_comparison.png")
    plt.close()

    print("\nFour graphs have been saved in the output folder.")


# -------------------- REPORT CARD GENERATOR --------------------

def create_all_report_cards(data):
    OUTPUT_DIR.mkdir(exist_ok=True)
    report_columns = [
        "student_id", "gender", "math score", "reading score",
        "writing score", "average", "percentage", "grade", "result"
    ]
    report_cards = data[report_columns].copy()
    report_cards.columns = [
        "Student ID", "Gender", "Maths", "Reading", "Writing",
        "Average", "Percentage", "Grade", "Result"
    ]
    report_cards.to_csv(OUTPUT_DIR / "all_report_cards.csv", index=False)
    print(f"\nReport cards for {len(data)} students saved to:")
    print(OUTPUT_DIR / "all_report_cards.csv")


def create_one_report_card(data):
    print("\nEnter a student ID such as STU001.")
    student_id = input("Student ID: ").strip().upper()
    student = data[data["student_id"].str.upper() == student_id]

    if student.empty:
        print("Student ID not found. Please check the ID and try again.")
        return

    student = student.iloc[0]
    report = f"""
========================================
             STUDENT REPORT CARD
========================================
Student ID : {student['student_id']}
Gender     : {student['gender']}

SUBJECT             MARKS
----------------------------------------
Mathematics         {student['math score']:.0f}/100
Reading             {student['reading score']:.0f}/100
Writing             {student['writing score']:.0f}/100
----------------------------------------
Average             {student['average']:.2f}/100
Percentage          {student['percentage']:.2f}%
Grade               {student['grade']}
Result               {student['result']}
========================================
Note: This is an automatically generated
academic performance report.
"""
    OUTPUT_DIR.mkdir(exist_ok=True)
    report_path = OUTPUT_DIR / f"{student_id}_report_card.txt"
    report_path.write_text(report, encoding="utf-8")
    print(report)
    print(f"Report card saved to: {report_path}")


# -------------------- MAIN MENU --------------------

def main():
    print("\nWelcome to Student Performance Analysis & Report Card Generator!")
    data = load_data()

    if data is None:
        return

    while True:
        print("\n--------------- MAIN MENU ---------------")
        print("1. View student performance analysis")
        print("2. Save analysis files")
        print("3. Create performance graphs")
        print("4. Generate report cards for all students")
        print("5. Generate one student's report card")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            show_overview(data)
        elif choice == "2":
            save_analysis(data)
        elif choice == "3":
            create_graphs(data)
        elif choice == "4":
            create_all_report_cards(data)
        elif choice == "5":
            create_one_report_card(data)
        elif choice == "6":
            print("Thank you for using the Student Performance Analysis project!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
