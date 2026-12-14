# Student Marks Management and Analysis

A Python-based mini-project for managing student marks, persisting records in CSV format, handling invalid inputs safely, and performing statistical analysis using NumPy.

## Aim
To build a clean CLI application in Python that stores student marks, calculates grades and percentages, and generates statistical insights (mean, highest/lowest totals, standard deviation, and subject-wise averages) using NumPy.

## Dataset Source
- Self-generated records entered via the interactive CLI menu and/or built-in sample data, stored locally in `students_marks.csv`.

## Key Features Implemented
- **Python Data Structures:** Uses lists and dictionaries to organize student roll numbers, names, and subject marks.
- **File Handling:** Reads from and writes to `students_marks.csv` using Python's `csv` module.
- **Exception Handling:** Uses `try-except` blocks and input validation to handle invalid numbers or out-of-range marks (0–100).
- **NumPy Analysis:** Computes class mean percentage, highest and lowest total scores, standard deviation, and subject-wise averages.

## How to Run
1. Ensure Python 3.x is installed.
2. Install NumPy:
   ```bash
   pip install numpy 