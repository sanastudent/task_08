
# Simple Calculator – Feature Specification

## 1. System Overview
This project is a simple command-line calculator that performs four basic arithmetic operations: addition, subtraction, multiplication, and division. The calculator takes two numerical inputs and an operator, processes the operation, and returns the result.

---

## 2. Functional Requirements

### **FR-1: Addition**
- The system must add two numbers and return the sum.

### **FR-2: Subtraction**
- The system must subtract the second number from the first number and return the difference.

### **FR-3: Multiplication**
- The system must multiply two numbers and return the product.

### **FR-4: Division**
- The system must divide the first number by the second number and return the quotient.

---

## 3. Inputs & Outputs

### **Inputs**
- `num1` → First numeric value (integer or float)
- `operator` → One of the following: `+`, `-`, `*`, `/`
- `num2` → Second numeric value (integer or float)

### **Outputs**
- A single numeric result based on the operation  
**OR**
- An error message for invalid input

Examples:
- `Result: 12`
- `Error: Invalid operator`
- `Error: Cannot divide by zero`

---

## 4. Error Handling

### **EH-1: Divide by Zero**
- If the operator is division (`/`) and `num2` is zero, the system must return:
  - `"Error: Cannot divide by zero"`

### **EH-2: Invalid Operator**
- If the operator is not one of `+`, `-`, `*`, `/`, the system must return:
  - `"Error: Invalid operator"`

### **EH-3: Non-numeric Input**
- If `num1` or `num2` is not a valid number, the system must return:
  - `"Error: Invalid number input"`

---

## 5. Constraints / Limitations
- The calculator supports only two-number operations.
- No advanced functions (e.g., square root, exponentiation, percentages).
- No equation parsing.
- No graphical user interface (GUI) required.
- Input and output will be text-based only.

---

