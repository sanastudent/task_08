# Data Model

This document describes the data entities for the Simple Calculator.

## Calculation Entity

| Field      | Type   | Description                | Constraints                               |
|------------|--------|----------------------------|-------------------------------------------|
| `num1`     | float  | The first number.          | Must be a valid number.                   |
| `operator` | string | The arithmetic operator.   | Must be one of `+`, `-`, `*`, `/`.        |
| `num2`     | float  | The second number.         | Must be a valid number. Cannot be 0 if operator is `/`. |
| `result`   | float  | The result of the calculation. |                                           |
