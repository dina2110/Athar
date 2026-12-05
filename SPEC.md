# Project Specification: Student Marks and Grades Analyzer

## Purpose
Create a Python 3.11 script that reads student marks from `marks.csv`, calculates each student's average, and prints the average and letter grade.

## Input
The CSV file must contain these columns:
- `Student`: the student's made-up name
- `Mark1`, `Mark2`, `Mark3`: three numeric marks, each from 0 to 100

The project uses synthetic data only. The supplied CSV contains seven fictional students.

## Output
For every valid student record, print the student's name, average to two decimal places, and letter grade.

## Grade bands
- A: average is 90 or above
- B: average is 80 to less than 90
- C: average is 70 to less than 80
- D: average is 60 to less than 70
- F: average is below 60

## Edge cases and expected behavior
1. **Empty file or header-only file:** print that no valid student records were found.
2. **Missing name or mark:** skip that row and print a warning identifying its row number.
3. **Mark above 100 (or below 0):** skip that row and print a warning. Marks must be in the range 0–100.

A row containing a non-numeric mark is also skipped with a warning. A missing file or incorrect CSV columns produces a clear error message.

## Five checks
1. Mona's marks (95, 88, 92) produce an average of 91.67 and grade A.
2. Omar's marks (78, 81, 75) produce an average of 78.00 and grade C.
3. A header-only CSV prints the no-valid-records message.
4. A row with a blank mark is skipped with a missing-data warning.
5. A row containing 105 as a mark is skipped with an out-of-range warning.
