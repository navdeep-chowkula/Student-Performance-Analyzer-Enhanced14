# CampusSolve – Student Performance Analyzer

## Overview
A beginner-friendly Python terminal application to record student marks, calculate totals/averages/grades, search records, identify warnings, and generate reports and charts.

## Requirements
- Python 3.10 or newer
- Matplotlib is optional (only needed for chart generation)

## Run on Windows 10/11
1. Extract this ZIP.
2. Open the extracted `CampusSolve_Student_Performance_Analyzer` folder.
3. In File Explorer's address bar type `cmd` and press Enter.
4. Run `python --version`.
5. Run `python main.py`. If needed, use `py main.py`.
6. Choose menu options. Choose `0` to save and exit.

## Optional chart library
Run `python -m pip install matplotlib`, then choose menu option 7.

## Features
- Menu-driven terminal interface
- Validation for IDs, names, semesters and marks (0–100)
- Subject totals, averages, grades and pass status
- Local JSON persistence and CSV export
- Keyword, department and semester search
- Executive summary, grade distribution and warning indicators
- Bulk CSV import with row-by-row error messages
- Markdown and plain-text report exports
- Optional Matplotlib subject-average chart
- Audit log

## Rules used in this demo
Grades: A+ (90+), A (80+), B (70+), C (60+), D (50+), E (40+), F (below 40). A student passes only when every subject is at least 40. Warnings flag averages below 50, marks at/above 98, marks below 40, and overdue unsubmitted assignments.

## Data privacy
Records are stored locally in `data/students.json` and CSV files. No cloud server is used. Sample data is fictional. Do not enter sensitive real student data without permission.

## Tests
Run `python -m unittest discover -s tests -v`.
