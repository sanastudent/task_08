from src.calculator import add, subtract, multiply, divide, main
import pytest
from unittest.mock import patch
import sys
from io import StringIO

def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(-1, -1) == -2

def test_subtract():
    assert subtract(10, 5) == 5
    assert subtract(-1, 1) == -2
    assert subtract(-1, -1) == 0

def test_multiply():
    assert multiply(3, 4) == 12
    assert multiply(-1, 1) == -1
    assert multiply(-1, -1) == 1

def test_divide():
    assert divide(10, 2) == 5
    assert divide(-1, 1) == -1
    assert divide(-1, -1) == 1
    assert divide(5, 2) == 2.5

def test_divide_by_zero():
    with pytest.raises(ValueError, match="Cannot divide by zero."):
        divide(10, 0)

# Helper for testing CLI output
@pytest.fixture
def capsys_cli(capsys):
    def _cli_runner(args):
        with patch.object(sys, 'argv', ['calculator.py'] + args):
            with pytest.raises(SystemExit) as pytest_wrapped_e:
                main()
            return capsys.readouterr(), pytest_wrapped_e.type, pytest_wrapped_e.value.code
    return _cli_runner

def test_cli_invalid_operator(capsys_cli):
    (out, err), exc_type, exc_code = capsys_cli(["10", "%", "5"])
    assert "Error: Invalid operator. Supported operators are +, -, *, /." in err
    assert exc_code == 1

def test_cli_non_numeric_input(capsys_cli):
    (out, err), exc_type, exc_code = capsys_cli(["ten", "+", "5"])
    assert "error: argument num1: invalid float value: 'ten'" in err
    assert exc_code == 2 # argparse exits with code 2 for parsing errors
