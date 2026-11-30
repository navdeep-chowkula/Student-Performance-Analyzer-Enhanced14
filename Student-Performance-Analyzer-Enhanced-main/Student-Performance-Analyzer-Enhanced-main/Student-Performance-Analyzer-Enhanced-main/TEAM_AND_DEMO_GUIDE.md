# Team and Demo Guide

## Suggested division for 3 students
- **Student 1:** Introduction, problem statement, terminal menu, add record and validation.
- **Student 2:** Totals, averages, grades, pass criteria, viewing/searching and analytics.
- **Student 3:** JSON/CSV storage, import/export, reports, charts, testing, limitations and conclusion.

All students should understand the complete application.

## 4-minute demo
1. Run `python main.py`.
2. Choose 2 to view sample records.
3. Choose 4 to show summary, subject averages and warnings.
4. Choose 3 to search by sample ID or name.
5. Choose 6 to export CSV and reports.
6. Choose 7 to create a chart (requires Matplotlib).
7. Choose 0 to save and exit.

To demonstrate validation, choose 1 and enter an invalid mark such as 120. The app should reject it.

## Short presentation script
Good morning. Our project is CampusSolve – Student Performance Analyzer. It is a Python terminal application that helps organize student marks and analyse academic performance. It validates entries, calculates totals, averages and grades, saves records locally, supports search and CSV import/export, and creates summary reports. We also included warning indicators and an optional chart. The project uses Python, JSON, CSV and optional Matplotlib. Thank you.

## Viva questions
1. **Purpose?** Store and analyse student performance records.
2. **Why Python?** Readable syntax and useful standard libraries.
3. **What is a dictionary?** A key-value data structure; marks are stored by subject.
4. **What is a dataclass?** A concise way to define classes mainly used to store data.
5. **What is JSON?** A text format for structured data.
6. **What is CSV?** A tabular text format.
7. **Why validate marks?** To reject invalid values and protect calculations.
8. **How is average calculated?** Total of five subject marks divided by five.
9. **When does a student pass?** Every subject mark is at least 40.
10. **What is Matplotlib?** An optional library for charts.
11. **What is exception handling?** Managing runtime errors using try/except.
12. **Does it use cloud storage?** No, records are stored locally.
13. **What is bulk import?** Reading and validating many rows from a CSV.
14. **What is an audit log?** A text record of important actions.
15. **Future scope?** GUI, database, authentication and cloud backup.
