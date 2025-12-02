# CLI Contract

This document defines the command-line interface for the Simple Calculator.

## Command

`python -m calculator`

## Arguments

| Argument   | Type   | Description              | Required |
|------------|--------|--------------------------|----------|
| `num1`     | number | The first number.        | Yes      |
| `operator` | string | The arithmetic operator. | Yes      |
| `num2`     | number | The second number.       | Yes      |

## Usage

```bash
python -m calculator <num1> <operator> <num2>
```

## Success Output

The result of the calculation is printed to standard output.

```
15
```

## Error Output

Error messages are printed to standard error.

```
Error: Division by zero is not allowed.
```
```
Error: Invalid operator. Supported operators are +, -, *, /.
```
```
Error: Invalid number input. Please provide valid numbers.
```
