# Simple Command-Line Calculator

This is a simple command-line calculator that performs basic arithmetic operations: addition, subtraction, multiplication, and division.

## Features

-   Performs addition, subtraction, multiplication, and division.
-   Handles division by zero error.
-   Handles invalid operator error.
-   Handles non-numeric input error.

## Prerequisites

-   Python 3.11 or higher

## Installation

1.  Clone this repository:
    ```bash
    git clone <repository_url>
    cd <repository_name>
    ```
2.  (Optional but recommended) Create and activate a virtual environment:
    ```bash
    python -m venv .venv
    # On Windows
    .venv\Scripts\activate
    # On macOS/Linux
    source .venv/bin/activate
    ```
3.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

To use the calculator, run the `calculator.py` script from the `src` directory with three arguments: `num1`, `operator`, and `num2`.

```bash
python -m src.calculator <num1> <operator> <num2>
```

### Examples

-   **Addition**:
    ```bash
    python -m src.calculator 10 + 5
    # Output: 15.0
    ```
-   **Subtraction**:
    ```bash
    python -m src.calculator 10 - 5
    # Output: 5.0
    ```
-   **Multiplication**:
    ```bash
    python -m src.calculator 3 * 4
    # Output: 12.0
    ```
-   **Division**:
    ```bash
    python -m src.calculator 10 / 4
    # Output: 2.5
    ```

### Error Handling Examples

-   **Division by Zero**:
    ```bash
    python -m src.calculator 10 / 0
    # Output: Error: Cannot divide by zero.
    ```
-   **Invalid Operator**:
    ```bash
    python -m src.calculator 10 % 5
    # Output: Error: Invalid operator. Supported operators are +, -, *, /.
    ```
-   **Non-numeric Input**:
    ```bash
    python -m src.calculator ten + 5
    # Output: usage: calculator.py [-h] num1 operator num2
    # calculator.py: error: argument num1: invalid float value: 'ten'
    ```

## Running Tests

To run the unit tests, make sure you have `pytest` installed (from `requirements.txt`) and run the following command from the project root:

```bash
pytest tests/
```
