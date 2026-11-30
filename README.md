# Student Performance Analysis & Report Card Generator

## Project overview
This beginner-friendly Python project analyses students' examination marks and creates report cards. It uses the **Students Performance in Exams** dataset from Kaggle.

## Features
- Reads student data from a CSV file using Pandas.
- Calculates each student's average and percentage.
- Assigns grades using a simple, clearly defined grading scale.
- Marks a student as **Pass** only when all three subject marks are at least 40. Otherwise, the result is **Needs Improvement**.
- Displays overall statistics, subject averages, top 10 students and grade distribution.
- Creates four graphs.
- Exports analysis files and report cards.

## Dataset
Download the CSV dataset from:
https://www.kaggle.com/datasets/spscientist/students-performance-in-exams

1. Download and extract the Kaggle ZIP file.
2. Copy `StudentsPerformance.csv` into the `dataset` folder.
3. The final path should be `dataset/StudentsPerformance.csv`.

The original dataset does not include student names or student IDs. This project creates IDs such as `STU001` based on each row's position in the dataset. These are project-generated IDs, not real school IDs.

## Requirements
- Python 3
- pandas
- numpy
- matplotlib
- seaborn

## Run the project on macOS
Open Terminal in this project folder and run:

```bash
python3 -m pip install -r requirements.txt
python3 main.py
```

If your system blocks a global package installation, create a virtual environment first:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 main.py
```

## Main menu
1. View student performance analysis
2. Save analysis files
3. Create performance graphs
4. Generate report cards for all students
5. Generate one student's report card
6. Exit

## Output files
The program creates these files in `output/`:
- `student_analysis.csv`
- `subject_summary.csv`
- `all_report_cards.csv`
- `subject_averages.png`
- `grade_distribution.png`
- `marks_distribution.png`
- `gender_comparison.png`
- One text report card when you choose an individual student.

## Grading scale used in this project
| Average | Grade |
|---|---|
| 90–100 | A+ |
| 80–89.99 | A |
| 70–79.99 | B |
| 60–69.99 | C |
| 50–59.99 | D |
| Below 50 | F |

This is a sample project grading scale, not an official school or university grading policy.

## Important note
The dataset is anonymised and contains demographic and test-preparation information as well as scores. The project uses those fields only for basic group comparisons; group averages do not explain or prove why individual students received particular marks.
