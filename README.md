# Python Calculator Package

A reusable Python calculator package built using modular programming and Python packaging principles. It supports addition, subtraction, multiplication, and division, with exception handling and automated testing using Pytest.

**GitHub Repository:** https://github.com/shra1kumar25/python-packages-practice

---

## 1. Project Overview

This project demonstrates how to develop a reusable Python package and integrate it into Python applications.

The calculator operations are separated into individual modules, making the package modular, maintainable, reusable, and easy to extend.

### Key Features

- Addition
- Subtraction
- Multiplication
- Division
- Division-by-zero exception handling
- Reusable Python package
- Package installation using pip
- Editable package installation
- Automated testing using Pytest
- Git and GitHub version control

---

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3 | Core programming language |
| Python Modules | Separate calculator operations |
| Python Packages | Reusable code organization |
| pip | Package installation |
| setuptools | Package building |
| pyproject.toml | Package configuration |
| Pytest | Automated testing |
| Git | Version control |
| GitHub | Source code hosting |
| Virtual Environment | Dependency isolation |

---

## 3. Project Architecture

```text
python-packages-practice/
│
├── calculator/
│   ├── __init__.py
│   ├── addition.py
│   ├── subtraction.py
│   ├── multiplication.py
│   └── division.py
│
├── tests/
│   └── test_calculator.py
│
├── second_app/
│   └── main.py
│
├── main.py
├── pyproject.toml
├── requirements.txt
└── .gitignore
```

### Directory Explanation

- `calculator/`: Contains the reusable calculator package.
- `addition.py`: Addition implementation.
- `subtraction.py`: Subtraction implementation.
- `multiplication.py`: Multiplication implementation.
- `division.py`: Division and exception handling.
- `__init__.py`: Exposes functions from the package.
- `tests/`: Contains automated test cases.
- `test_calculator.py`: Tests all four operations and division-by-zero handling.
- `main.py`: Demonstrates calculator functionality.
- `second_app/`: Contains a separate application example.
- `pyproject.toml`: Defines package build configuration.
- `requirements.txt`: Lists project testing dependencies.
- `.gitignore`: Excludes virtual environments and generated files.

---

## 4. Implementation Details

### 4.1 Addition

File: `calculator/addition.py`

```python
def add(a, b):
    return a + b
```

Example:

```python
add(10, 20)
```

Output:

```text
30
```

### 4.2 Subtraction

File: `calculator/subtraction.py`

```python
def sub(a, b):
    return a - b
```

Example:

```python
sub(20, 10)
```

Output:

```text
10
```

### 4.3 Multiplication

File: `calculator/multiplication.py`

```python
def multiply(a, b):
    return a * b
```

Example:

```python
multiply(10, 20)
```

Output:

```text
200
```

### 4.4 Division and Exception Handling

File: `calculator/division.py`

```python
def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")

    return a / b
```

Example:

```python
divide(20, 5)
```

Output:

```text
4.0
```

Division by zero:

```python
divide(10, 0)
```

Output:

```text
ZeroDivisionError: Cannot divide by zero
```

**Concept:** Exception handling prevents invalid division and raises a meaningful Python exception.

---

## 5. Package Initialization

File: `calculator/__init__.py`

```python
from .addition import add
from .subtraction import sub
from .multiplication import multiply
from .division import divide
```

This makes the calculator functions available directly through the package.

Instead of importing each module separately:

```python
from calculator import add, sub, multiply, divide
```

**Concepts:**
- Python packages
- Module imports
- Relative imports
- Package initialization
- Code reusability

---

## 6. Main Application

File: `main.py`

```python
from calculator import add, sub, multiply, divide

print("Addition:", add(100, 200))
print("Subtraction:", sub(200, 100))
print("Multiplication:", multiply(10, 20))
print("Division:", divide(100, 20))
```

### Application Output

```text
Addition: 300
Subtraction: 100
Multiplication: 200
Division: 5.0
```

---

## 7. Python Package Configuration

File: `pyproject.toml`

This file defines the project's Python packaging and build configuration.

It uses setuptools as the build backend.

The package distribution name is `my-calculator`, while the importable Python package name is `calculator`.

---

## 8. Virtual Environment

A virtual environment isolates project dependencies.

Create:

```bash
python -m venv venv
```

Activate on Ubuntu/WSL:

```bash
source venv/bin/activate
```

Deactivate:

```bash
deactivate
```

**Concept:** Dependency isolation prevents conflicts between different Python projects.

---

## 9. Package Installation

Install the local package:

```bash
python -m pip install .
```

Install in editable mode:

```bash
python -m pip install -e .
```

Editable installation allows changes to the local package source to be reflected without reinstalling it.

Verify the package:

```bash
python -m pip show my-calculator
```

---

## 10. Dependency Management

File: `requirements.txt`

```text
pytest
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

**Concept:** Dependency management makes it easier to reproduce the testing environment.

---

## 11. Automated Testing Using Pytest

File: `tests/test_calculator.py`

```python
import pytest

from calculator import add, sub, multiply, divide


def test_addition():
    assert add(10, 20) == 30


def test_subtraction():
    assert sub(20, 10) == 10


def test_multiplication():
    assert multiply(10, 20) == 200


def test_division():
    assert divide(20, 5) == 4


def test_division_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)
```

### Run Tests

```bash
python -m pytest tests/ -v
```

### Actual Test Result

```text
5 passed in 0.04s
```

### Test Coverage

| Test | Expected Result | Status |
|---|---|---|
| Addition | 30 | Passed |
| Subtraction | 10 | Passed |
| Multiplication | 200 | Passed |
| Division | 4 | Passed |
| Division by zero | ZeroDivisionError | Passed |

**Concepts:**
- Unit testing
- Assertions
- Test functions
- Exception testing
- Automated validation
- Pytest

---

## 12. Git and GitHub Integration

The project was initialized as a Git repository and pushed to GitHub.

### Commands Used

Initialize Git:

```bash
git init
```

Stage files:

```bash
git add .
```

Check staged changes:

```bash
git status
```

Validate whitespace:

```bash
git diff --cached --check
```

Commit changes:

```bash
git commit -m "Add division and automated tests to calculator package"
```

Connect GitHub:

```bash
git branch -M main
git remote add origin https://github.com/shra1kumar25/python-packages-practice.git
```

Push:

```bash
git push -u origin main
```

**GitHub Repository:**

https://github.com/shra1kumar25/python-packages-practice

---

## 13. Important Python Concepts Learned

| Concept | Implementation |
|---|---|
| Functions | Calculator operations |
| Modules | Individual operation files |
| Packages | Calculator directory |
| Relative Imports | Package initialization |
| Exception Handling | Division by zero |
| Package Configuration | pyproject.toml |
| Package Installation | pip |
| Editable Installation | pip install -e . |
| Virtual Environment | venv |
| Dependency Management | requirements.txt |
| Unit Testing | Pytest |
| Assertions | Expected vs actual results |
| Version Control | Git |
| Remote Repository | GitHub |

---

## 14. Current Project Status

| Implementation | Status |
|---|---|
| Addition | Completed |
| Subtraction | Completed |
| Multiplication | Completed |
| Division | Completed |
| Exception Handling | Completed |
| Package Initialization | Completed |
| Package Installation | Completed |
| Editable Installation | Completed |
| Pytest Integration | Completed |
| Five Automated Tests | Passed |
| Dependency Management | Completed |
| Git Initialization | Completed |
| GitHub Push | Completed |
| GitHub Actions CI | Not implemented |

---

## 15. What This Project Demonstrates

This project demonstrates practical knowledge of:

1. Building reusable Python packages.
2. Organizing code using modules and packages.
3. Handling exceptions in Python.
4. Installing and managing local Python packages.
5. Creating isolated Python environments.
6. Writing automated unit tests.
7. Managing dependencies.
8. Maintaining source code using Git and GitHub.

---

## 16. Future Enhancements

- Add GitHub Actions for automated testing.
- Add more calculator operations such as modulus and power.
- Add interactive command-line input.
- Add additional test cases for edge conditions.
- Publish the package to PyPI.
- Add package versioning and release management.

---

**Project:** Python Calculator Package  
**Language:** Python  
**Testing:** Pytest  
**Version Control:** Git and GitHub  
**Repository:** https://github.com/shra1kumar25/python-packages-practice
