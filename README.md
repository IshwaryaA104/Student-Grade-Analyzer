# Student Grade Analyzer Using Python

## Project Overview
The Student Grade Analyzer is a simple command-line Python application that accepts a student's name and subject-wise marks, then generates an academic performance report.

## Objectives
- Practise Python variables and data types.
- Use conditionals, loops, functions, lists/dictionaries and input validation.
- Calculate total and average marks.
- Determine a letter grade and pass/fail status.
- Display a clear student performance report.

## Features
1. Accepts the student's name.
2. Accepts between 1 and 10 subjects.
3. Collects marks for each subject (0 to 100).
4. Validates empty names, invalid numbers and out-of-range marks.
5. Calculates total and average marks.
6. Assigns a grade using the average.
7. Declares PASS only when every subject mark is at least 35; otherwise, declares FAIL.
8. Displays a formatted performance report.

## Grade Criteria

| Average Mark | Grade |
|---|---|
| 90–100 | A+ |
| 80–89.99 | A |
| 70–79.99 | B |
| 60–69.99 | C |
| 50–59.99 | D |
| Below 50 | F |

**Pass rule:** The student must score at least 35 in every subject.

## Requirements
- Python 3.8 or later
- VS Code, IDLE, terminal, or Google Colab

No external Python packages are required.

## How to Run

### Using VS Code or a terminal
1. Download or clone this repository.
2. Open the project folder in VS Code.
3. Open the terminal in that folder.
4. Run:

```bash
python main.py
```

On some systems, use:

```bash
python3 main.py
```

### Using Google Colab
1. Open Google Colab.
2. Upload `main.py` or copy its code into a code cell.
3. Run the cell and enter the requested details in the input prompts.

## Sample Output

```text
==============================================
             STUDENT GRADE ANALYZER
==============================================
Enter student name: Anu
Enter number of subjects (1-10): 3
Enter name of subject 1: Python
Enter marks for Python (0-100): 92
Enter name of subject 2: Mathematics
Enter marks for Mathematics (0-100): 85
Enter name of subject 3: English
Enter marks for English (0-100): 78

==============================================
             STUDENT PERFORMANCE REPORT
==============================================
Student Name : Anu
----------------------------------------------
Subject                       Marks
----------------------------------------------
Python                        92.00
Mathematics                   85.00
English                       78.00
----------------------------------------------
Total Marks                  255.00
Average                       85.00
Grade                             A
Result                         PASS
==============================================
Congratulations! Keep up the good work.
==============================================
```

## Project Structure

```text
Student-Grade-Analyzer/
├── main.py
├── README.md
└── screenshots/
    └── (Add your program output screenshot here)
```

## Concepts Used
- Variables and data types
- `input()` and type conversion
- `if`, `elif`, and `else`
- `while` and `for` loops
- Functions
- Dictionary
- `sum()` and `all()`
- Input validation and formatted output

## Future Improvements
- Save student reports to a CSV file.
- Support multiple students in one run.
- Add a graphical user interface.

## Author
Add your name here before publishing, if required.
