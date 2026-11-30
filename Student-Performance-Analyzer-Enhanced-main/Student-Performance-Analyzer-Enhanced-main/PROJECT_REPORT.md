# CampusSolve – Student Performance Analyzer

## Introduction
CampusSolve is a Python application for local student mark entry, performance analysis, search and reporting.

## Problem statement
Manual calculation of marks, totals, averages and grades can be slow and error-prone. Records spread across files are difficult to search and summarize. CampusSolve provides structured entry, validation, local persistence and summaries.

## Objectives
- Record student details and marks in five subjects.
- Validate user inputs and mark ranges.
- Calculate totals, averages, grades and pass status.
- Store records locally in JSON and exchange data using CSV.
- Search by keyword, department and semester.
- Generate executive summaries, warning indicators and charts.

## Technology
Python 3.10+, dataclasses, json, csv, datetime, pathlib, unittest and optional Matplotlib.

## Modules
`models.py` defines records and calculations; `validation.py` validates input; `storage.py` handles JSON/CSV and audit logs; `analytics.py` calculates metrics and warnings; `reports.py` creates Markdown/text summaries; `charts.py` creates optional Matplotlib charts; `cli.py` provides the menu.

## Data model and calculations
Each record has ID, name, department, semester, five subject marks, optional assignment due date and submission status. Marks range from 0 to 100. Total is the sum of five marks; average is total divided by five. Grades: A+ 90+, A 80+, B 70+, C 60+, D 50+, E 40+, F below 40. PASS requires every subject to be at least 40.

## Validation and warnings
Blank names, invalid IDs, semesters outside 1–8, non-numeric marks and marks outside 0–100 are rejected. Warnings flag low average, unusually high mark, subject mark below pass mark and overdue unsubmitted assignment. Thresholds are configurable in `campussolve/config.py`.

## Storage and testing
Records persist in `data/students.json`; CSV import/export is supported. Row errors are reported individually. Unit tests cover calculations, invalid marks, search, JSON round-trip and summary.

## Limitations and future scope
This is a local terminal prototype without authentication, cloud sync, institutional integration or a multi-user database. Future improvements could include Tkinter GUI, database storage, role-based access and secure cloud backup.

## Conclusion
CampusSolve demonstrates Python data structures, validation, file handling, modular programming and optional visualization for student performance analysis.
