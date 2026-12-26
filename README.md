# Python Packages Practice – Reusable Calculator Package

### Objective

Build a reusable Python calculator package that can be imported into multiple applications.

The package supports:
- Addition
- Subtraction
- Multiplication
- Division
- Integer and float validation
- Boolean and invalid-input rejection
- Exception handling
- Unit testing
- Package installation and reuse across applications

---

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Python modules | Separate calculator operations |
| Python packages | Organize reusable modules |
| `__init__.py` | Expose package functions |
| Setuptools | Package configuration and building |
| `pyproject.toml` | Modern Python package configuration |
| pip | Install the reusable package |
| Pytest | Automated unit testing |
| Black | Code formatting |
| Pylint | Code quality and linting |
| Mypy | Static type checking |
| Bandit | Python security scanning |
| pip-audit | Dependency vulnerability auditing |
| Git and GitHub | Version control and source-code hosting |

---

## 3. Project Structure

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
├── README.md
└── .gitignore
```

### Folder and file responsibilities

| File | Responsibility |
|---|---|
| `calculator/` | Contains the reusable calculator package |
| `__init__.py` | Exposes calculator functions |
| `addition.py` | Addition implementation |
| `subtraction.py` | Subtraction implementation |
| `multiplication.py` | Multiplication implementation |
| `division.py` | Division and zero-division handling |
| `tests/` | Automated test cases |
| `test_calculator.py` | Tests calculator operations and validation |
| `main.py` | Main application demonstrating package usage |
| `second_app/` | Demonstrates reuse from another application |
| `pyproject.toml` | Package metadata and build configuration |
| `requirements.txt` | Development/testing dependencies |
| `README.md` | Project documentation |

---

## 4. Python Modules and Packages

### What is a Python module?

A Python module is a `.py` file containing reusable functions, classes, or variables.

Examples:
- `addition.py`
- `subtraction.py`
- `multiplication.py`
- `division.py`

### What is a Python package?

A Python package is a collection of related Python modules organized in a directory.

The `calculator` directory groups the four mathematical operation modules into one reusable package.

### Why use packages?

- Code reusability
- Better organization
- Separation of responsibilities
- Easier maintenance
- Easier testing
- Reuse across multiple applications

---

## 5. Calculator Package Implementation

### 5.1 Addition – `calculator/addition.py`

```python
def add(a: float, b: float) -> float:
    """Return the sum of two numbers."""

    if isinstance(a, bool) or isinstance(b, bool):
        raise TypeError("Boolean values are not allowed")

    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Inputs must be integers or floats")

    return a + b
```

**Concepts implemented:**
- Function definition
- Type hints
- `isinstance()` validation
- Boolean rejection
- `TypeError` exception
- Arithmetic operation

### 5.2 Subtraction – `calculator/subtraction.py`

```python
def sub(a: float, b: float) -> float:
    """Return the difference between two numbers."""

    if isinstance(a, bool) or isinstance(b, bool):
        raise TypeError("Boolean values are not allowed")

    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Inputs must be integers or floats")

    return a - b
```

### 5.3 Multiplication – `calculator/multiplication.py`

```python
def multiply(a: float, b: float) -> float:
    """Return the product of two numbers."""

    if isinstance(a, bool) or isinstance(b, bool):
        raise TypeError("Boolean values are not allowed")

    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Inputs must be integers or floats")

    return a * b
```

### 5.4 Division – `calculator/division.py`

```python
def divide(a: float, b: float) -> float:
    """Return the quotient of two numbers."""

    if isinstance(a, bool) or isinstance(b, bool):
        raise TypeError("Boolean values are not allowed")

    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Inputs must be integers or floats")

    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")

    return a / b
```

**Important:** Input validation happens before the calculation. Division additionally checks for a zero divisor.

---

## 6. Package Initialization – `calculator/__init__.py`

The `__init__.py` file exposes all calculator functions.

```python
"""Reusable calculator package."""

from .addition import add
from .subtraction import sub
from .multiplication import multiply
from .division import divide
```

This allows the application to import functions directly:

```python
from calculator import add, sub, multiply, divide
```

Instead of importing each function from its individual module.

---

## 7. Data Type Validation

Implemented validation using Python's `isinstance()` function.

### Ten Python data types practiced

| Data type | Python example | Type |
|---|---|---|
| Integer | `10` | `int` |
| Float | `10.5` | `float` |
| String | `"Python"` | `str` |
| Boolean | `True` | `bool` |
| List | `[1, 2, 3]` | `list` |
| Tuple | `(1, 2, 3)` | `tuple` |
| Set | `{1, 2, 3}` | `set` |
| Dictionary | `{"name": "John"}` | `dict` |
| Complex | `2 + 3j` | `complex` |
| None | `None` | `NoneType` |

### Why use `isinstance()`?

It checks whether a value belongs to a specified type or class.

Example:

```python
value = 100

if isinstance(value, int):
    print("Integer value")
```

Output:

```text
Integer value
```

### Important Python behavior

In Python, `bool` is a subclass of `int`.

Therefore:

```python
isinstance(True, int)
```

Returns:

```text
True
```

That is why the calculator explicitly rejects Boolean values before accepting integers and floats.

---

## 8. Input Validation and Exception Handling

### Accepted inputs

- Integer values
- Floating-point values

### Rejected inputs

- Boolean values
- Strings
- Lists
- Tuples
- Dictionaries
- Other unsupported types

### Exception handling

| Exception | When it occurs |
|---|---|
| `TypeError` | Invalid input type or Boolean input |
| `ZeroDivisionError` | Dividing by zero |

Example:

```python
try:
    print(divide(100, 0))

except ZeroDivisionError as error:
    print("Math error:", error)

except TypeError as error:
    print("Input error:", error)
```

Output:

```text
Math error: Cannot divide by zero
```

The calculator raises exceptions so that the calling application can decide how to handle errors.

---

## 9. Main Application – `main.py`

The main application imports the reusable calculator package.

Example usage:

```python
from calculator import add, sub, multiply, divide

print("Addition:", add(100, 200))
print("Subtraction:", sub(200, 100))
print("Multiplication:", multiply(20, 10))
print("Division:", divide(100, 20))
```

### Output

```text
Addition: 300
Subtraction: 100
Multiplication: 200
Division: 5.0
```

The application can reuse the calculator functions without rewriting their logic.

---

## 10. Reusing the Package in Another Application

A separate application was created to demonstrate package reuse.

**Client project:** `~/calculator-client`

The `my-calculator` package was installed in the client's virtual environment.

Example import:

```python
from calculator.addition import add

print("Second App Addition:", add(100, 200))
```

Output:

```text
Second App Addition: 300
```

### What was demonstrated?

1. Created a reusable calculator package.
2. Configured package metadata.
3. Installed the package using pip.
4. Used the package from a separate application.
5. Verified that the same function worked in another virtual environment.

This demonstrates package reuse rather than copying source code between applications.

---

## 11. Package Configuration – `pyproject.toml`

The package was configured using Setuptools.

```toml
[build-system]
requires = ["setuptools"]
build-backend = "setuptools.build_meta"

[project]
name = "my-calculator"
version = "1.0.0"
description = "My reusable calculator package"

[tool.setuptools]
packages = ["calculator"]
```

### Explanation

| Configuration | Purpose |
|---|---|
| `[build-system]` | Defines the package build system |
| `setuptools` | Builds the Python package |
| `name` | Package name |
| `version` | Package version |
| `description` | Package description |
| `packages` | Specifies the package directory |

---

## 12. Dependencies – `requirements.txt`

The project includes:

```text
pytest
```

Pytest is used to execute automated tests.

---

## 13. Unit Testing – Pytest

Test file:

```text
tests/test_calculator.py
```

The calculator package was tested using Pytest.

### Test coverage areas

- Addition
- Subtraction
- Multiplication
- Division
- Valid numeric inputs
- Invalid input types
- Boolean rejection
- Division-by-zero handling

### Command executed

```bash
python -m pytest -v
```

### Verified result

```text
10 passed in 0.03s
```

<text>All 10 tests passed successfully in the latest test run.</text>

---

## 14. Code Quality and Security Auditing

The project also practiced Python quality and security tools.

| Tool | Implementation | Verified result |
|---|---|---|
| Black | Code formatting | Formatted 5 files |
| Pylint | Code quality analysis | Improved from 3.57/10 to 10.00/10 |
| Mypy | Static type checking | Passed for 5 files |
| Bandit | Python security scanning | Passed |
| pip-audit | Dependency vulnerability audit | No known vulnerabilities reported; local package skipped |

### Why these tools?

- **Black:** Maintains consistent code formatting.
- **Pylint:** Identifies code-quality issues and suggests improvements.
- **Mypy:** Checks type annotations and catches type-related issues.
- **Bandit:** Scans Python code for common security problems.
- **pip-audit:** Checks installed dependencies for known vulnerabilities.

---

## 15. Git and GitHub Workflow

Repository:

https://github.com/shra1kumar25/python-packages-practice

### Commands practiced

Initialize or verify Git:

```bash
git init
git status
```

Review changes:

```bash
git diff
```

Run tests:

```bash
python -m pytest -v
```

Stage selected files:

```bash
git add calculator/addition.py calculator/division.py calculator/multiplication.py calculator/subtraction.py main.py tests/test_calculator.py
```

Commit changes:

```bash
git commit -m "Add numeric input validation and calculator tests"
```

Push changes:

```bash
git push origin main
```

### Git synchronization issue and resolution

The initial push was rejected because GitHub contained newer commits.

Error:

```text
[rejected] main -> main (fetch first)
```

Resolved by using:

```bash
git pull --rebase origin main
```

Verified result:

```text
Successfully rebased and updated refs/heads/main.
```

The local commit was preserved and rebased on top of the remote branch. The subsequent push must be verified separately.

### Latest local commit

```text
a9f7251
Add numeric input validation and calculator tests
```

---

## 16. Important Python Concepts Learned

| Concept | Practical implementation |
|---|---|
| Modules | Separate `.py` files for calculator operations |
| Packages | Grouped modules under `calculator` |
| Imports | Imported functions into applications |
| `__init__.py` | Exposed package functions |
| Functions | Implemented four arithmetic operations |
| Type hints | Used function parameter and return annotations |
| `isinstance()` | Validated Python data types |
| Boolean handling | Explicitly rejected Boolean inputs |
| Exception handling | Used `TypeError` and `ZeroDivisionError` |
| Package metadata | Configured `pyproject.toml` |
| Setuptools | Configured package building |
| pip | Installed and reused the package |
| Virtual environments | Isolated package installations |
| Pytest | Automated unit testing |
| Code quality | Black and Pylint |
| Static analysis | Mypy |
| Security scanning | Bandit and pip-audit |
| Git | Version control and commits |
| GitHub | Remote repository synchronization |

---

## 17. Project Achievements

- Created a reusable Python calculator package.
- Organized four arithmetic operations into separate modules.
- Implemented package-level imports using `__init__.py`.
- Added integer and float input validation.
- Rejected Boolean and unsupported input types.
- Implemented division-by-zero exception handling.
- Practiced validation across 10 Python data types.
- Configured package metadata using Setuptools.
- Installed and reused the package in a separate application.
- Executed automated tests with 10 passing tests.
- Performed formatting, linting, static analysis, and security audits.
- Managed source code using Git and GitHub.

## 18. Final Project Summary

Built and tested a reusable Python calculator package with four arithmetic modules, numeric input validation, Boolean rejection, exception handling, package configuration, and Pytest coverage. Installed and reused the package in a separate application and practiced Python code quality, static analysis, security auditing, and GitHub version control.

**Core outcome:** Learned how to develop, configure, test, install, and reuse a Python package across multiple applications.
