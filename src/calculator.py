import argparse
import sys

def add(a, b):
    """Adds two numbers and returns the sum."""
    return a + b

def subtract(a, b):
    """Subtracts the second number from the first and returns the difference."""
    return a - b

def multiply(a, b):
    """Multiplies two numbers and returns the product."""
    return a * b

def divide(a, b):
    """
    Divides the first number by the second and returns the quotient.
    Raises ValueError if the second number is zero.
    """
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b

def main():
    parser = argparse.ArgumentParser(description="A simple command-line calculator.")
    parser.add_argument("num1", type=float, help="The first number.")
    parser.add_argument("operator", type=str, help="The operator (+, -, *, /).")
    parser.add_argument("num2", type=float, help="The second number.")
    args = parser.parse_args()

    result = None
    try:
        if args.operator == '+':
            result = add(args.num1, args.num2)
        elif args.operator == '-':
            result = subtract(args.num1, args.num2)
        elif args.operator == '*':
            result = multiply(args.num1, args.num2)
        elif args.operator == '/':
            result = divide(args.num1, args.num2)
        else:
            # This case will be handled by T020 later
            print("Error: Invalid operator. Supported operators are +, -, *, /.", file=sys.stderr)
            sys.exit(1)

        if result is not None:
            # Output for successful calculation, as per spec.md (FR-3)
            print(result)

    except ValueError as e:
        # Handles division by zero and other potential ValueErrors from functions
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        # Catch any other unexpected errors during calculation
        print(f"An unexpected error occurred: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
