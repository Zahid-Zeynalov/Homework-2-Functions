# Student Management System — Homework 2: Functions (Part II)

A Python project developed for **Proqramlaşdırmanın Əsasları-1** (**Chapter 8: Functions Part II**) that processes student information, analyzes scores, and demonstrates modular programming, PEP 8 standards, and unit testing.

## Topics Covered
- Passing a List
- Passing an Arbitrary Number of Arguments (`*args`)
- Storing Functions in Modules
- [Styling Functions (PEP 8)](https://peps.python.org/pep-0008/)
- Testing a Function

## Learning Objectives
By completing this assignment, you will be able to:
- Pass a list to a function and process its contents.
- Create functions that accept a variable number of arguments using `*args`.
- Store functions in a separate module and import them into another program.
- Follow Python's PEP 8 style guidelines.
- Write simple unit tests using the `unittest` module.

## Project Structure
```text
├── student_utils.py       # Utility module with helper functions
├── main.py                # Main program executing all tasks
└── test_student_utils.py  # Unit tests for student_utils
```

## Scenario & Given Data
You have been asked to develop a simple **Student Management System** for a university. Your program should process student information, analyze student scores, organize functions into a reusable module, follow PEP 8 coding standards, and include tests to verify that your functions work correctly.

```python
students = ["Ali", "Leyla", "Kamran", "Aysel"]
scores = [78, 91, 85, 67, 95, 88]
```

## Tasks & Requirements

### Task 1: Create a Utility Module (`student_utils.py`)
Create the following functions in `student_utils.py`:
- **`calculate_average(scores)`** — Returns the average score.
  - Example: `calculate_average([90, 80, 70])` → Expected Result: `80.0`
- **`get_highest_score(scores)`** — Returns the highest score in the list.
  - Example: `get_highest_score([90, 80, 70])` → Expected Result: `90`
- **`get_lowest_score(scores)`** — Returns the lowest score in the list.
  - Example: `get_lowest_score([90, 80, 70])` → Expected Result: `70`

### Task 2: Process a List of Students
In `student_utils.py`, create `process_students(student_list)`:
1. Receive a list of student names.
2. Display each name on a separate line.
3. Display the total number of students.

**Expected Output:**
```text
Students:
Ali
Leyla
Kamran
Aysel
Total Students: 4
```

### Task 3: Register Students Using `*args`
In `student_utils.py`, create `register_students(*students)` to accept any number of student names.

**Example:**
```python
register_students("Ali", "Leyla", "Kamran")
```

**Expected Output:**
```text
Registered Students:
Ali
Leyla
Kamran
Total: 3
```

### Task 4: Create the Main Program (`main.py`)
1. Import all functions from `student_utils.py`.
2. Use the provided `students` and `scores` lists.
3. Call all functions created in Tasks 1–3.

### Task 5: Follow PEP 8 Guidelines
- **Meaningful Function Names (snake_case):**
  - Correct: `calculate_average`, `get_highest_score`, `register_students`
  - Incorrect: `CalculateAverage`, `GetHighestScore`, `registerStudents`
- **Docstrings:** Add a short description immediately below every function definition:
  ```python
  def calculate_average(scores):
      """Return the average score."""
  ```
- **Indentation:** Use 4 spaces for indentation (do not use tabs).

### Task 6: Test Your Functions (`test_student_utils.py`)
Import the `unittest` module and write at least **three unit tests**:
- **Test Case 1:** `calculate_average([90, 80, 70])` → Expected Result: `80.0`
- **Test Case 2:** `get_highest_score([90, 80, 70])` → Expected Result: `90`
- **Test Case 3:** `get_lowest_score([90, 80, 70])` → Expected Result: `70`

## How to Run

### Run the main program
```bash
python main.py
```

**Expected Output:**
```text
Average Score: 84.0
Highest Score: 95
Lowest Score: 67
Students:
Ali
Leyla
Kamran
Aysel
Total Students: 4
Registered Students:
Ali
Leyla
Kamran
Total: 3
```

### Run the unit tests
```bash
python -m unittest test_student_utils.py
```

## Files to Submit
- `student_utils.py`
- `main.py`
- `test_student_utils.py`

## Grading Rubric
| Criteria | Points |
| :--- | :---: |
| Functions work correctly | 30 |
| Passing a list to a function | 20 |
| Correct use of `*args` | 15 |
| Creating and importing a module | 15 |
| PEP 8 compliance | 10 |
| Unit testing | 10 |
| **Total** | **100** |

## Academic Integrity
All submitted work must be your own. Do not copy code from classmates, online repositories, or AI-generated solutions. Use course materials, lecture notes, and official Python documentation as learning resources.
