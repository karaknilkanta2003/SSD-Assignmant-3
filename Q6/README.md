# Octal Calculator

A Python implementation of a calculator that evaluates mathematical expressions using the octal (base-8) number system.

## Features

- **Arithmetic Operations**: Addition (+), Subtraction (-), Multiplication (*), Division (/), Modulo (%), Exponentiation (^)
- **PEMDAS Order**: Follows correct order of operations with support for nested parentheses
- **Variable Bindings**: `LET <variable> = <value> IN <expression>` syntax with local scoping
- **User-Defined Functions**: `DEF <name>(<params>) = <expression>` with support for recursion
- **Conditional Expressions**: `IF <condition> THEN <expr1> ELSE <expr2>` with comparison operators
- **Octal Format**: All inputs and outputs are in octal (base-8) format

## Requirements

- Python 3.6 or higher
- No external libraries required (uses only standard library)

## Installation

No installation needed. Simply ensure you have Python 3.6+ installed.

## File Structure

```
Q6/
├── octal_calculator.py   # Main calculator implementation
├── exceptions.py         # Custom exception classes
├── test_cases.py         # Comprehensive test suite
├── README.md            # This file
└── Report.pdf           # Documentation
```

## Usage

### Interactive Mode

Run the calculator in interactive mode:

```bash
python octal_calculator.py
```

This starts a REPL where you can enter expressions:

```
>>> 10 + 7
"17"
>>> LET x = 10 IN x * x
"100"
>>> DEF square(x) = x * x
"0"
>>> square(5)
"31"
>>> IF 10 > 7 THEN 5 ELSE 3
"5"
```

### Programmatic Usage

```python
from octal_calculator import OctalCalculator

calc = OctalCalculator()

# Basic arithmetic
result = calc.evaluate("10 + 7")  # Returns "17"

# Variables
result = calc.evaluate("LET x = 5 IN x * x")  # Returns "31"

# Functions
calc.evaluate("DEF square(x) = x * x")
result = calc.evaluate("square(10)")  # Returns "100"

# Conditionals
result = calc.evaluate("IF 10 > 7 THEN 5 ELSE 3")  # Returns "5"
```

## Running Tests

Run the comprehensive test suite:

```bash
python test_cases.py
```

This will execute all test cases covering:
- Basic arithmetic operations
- PEMDAS order of operations
- Nested parentheses
- Variable bindings (LET)
- User-defined functions
- Recursive functions
- Conditional expressions
- Combined features
- Octal conversions
- Error handling
- Edge cases

## Syntax

### Arithmetic Expressions
- Basic: `10 + 7`, `20 * 5`, `100 / 10`
- With parentheses: `(2 + 3) * 4`
- Exponentiation: `2 ^ 3`
- Modulo: `17 % 10`

### Variable Bindings
```
LET <variable> = <octal_value> IN <expression>
```
Example: `LET x = 10 IN x + 7`

Nested bindings are supported:
```
LET x = 10 IN LET y = 7 IN x + y
```

### Function Definitions
```
DEF <function_name>(<param1>, <param2>, ...) = <expression>
```
Example: `DEF square(x) = x * x`

Call with: `square(5)`

Recursive functions are supported with a depth limit of 1000.

### Conditional Expressions
```
IF <condition> THEN <expression1> ELSE <expression2>
```
Example: `IF 10 > 7 THEN 5 ELSE 3`

Comparison operators: `==`, `!=`, `<`, `>`, `<=`, `>=`

## Assumptions and Constraints

1. **Octal Input/Output**: All numbers must be valid octal (digits 0-7 only)
2. **Integer Division**: Division returns integer results (no fractions)
3. **No Negative Numbers**: Results must be non-negative (subtraction that would yield negative raises error)
4. **Recursion Limit**: Maximum 1000 recursive function calls
5. **Keywords**: Case-insensitive keywords: LET, IN, DEF, IF, THEN, ELSE
6. **Manual Parsing**: No use of eval() or exec() - implements manual parsing
7. **No External Math Libraries**: SymPy and NumPy are not used

## Error Handling

The calculator provides detailed error messages for:
- Invalid octal numbers (containing digits 8 or 9)
- Division by zero
- Syntax errors (mismatched parentheses, unexpected tokens)
- Undefined variables or functions
- Argument count mismatches in function calls
- Recursion depth exceeded
- Invalid expressions

## Examples

```python
# Basic arithmetic
"10 + 7" → "17"
"2 * 3 ^ 2" → "22"

# Variables
"LET x = 10 IN x + 7" → "17"

# Functions
"DEF square(x) = x * x"
"square(5)" → "31"

# Recursion
"DEF sum_squares(n) = IF n <= 0 THEN 0 ELSE n * n + sum_squares(n - 1)"
"sum_squares(5)" → "107"

# Conditionals
"IF 10 > 7 THEN 5 ELSE 3" → "5"
```

## Design Decisions

1. **Recursive Descent Parser**: Implements a manual recursive descent parser for maximum control
2. **Token-Based Parsing**: Tokenizes input first for better error reporting
3. **Scoped Variables**: Variables use lexical scoping (local to their LET binding)
4. **Function Storage**: Functions are stored globally and persist across evaluations
5. **Assertions**: Includes meaningful assertions at critical points for validation
6. **Custom Exceptions**: Hierarchical exception system for clear error messages

## Author

Created for Python Programming Assignment Q6 (20 Marks)

## License

Educational use only.
