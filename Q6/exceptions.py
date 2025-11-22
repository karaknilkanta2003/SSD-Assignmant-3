"""
Custom Exception Classes for Octal Calculator
Defines a hierarchy of exceptions for handling errors in octal expression evaluation.
"""


class OctalCalculatorError(Exception):
    """Base exception class for all octal calculator errors"""
    pass


class InvalidOctalError(OctalCalculatorError):
    """Raised when an invalid octal number is encountered"""
    def __init__(self, value, message="Invalid octal number"):
        self.value = value
        self.message = f"{message}: '{value}' contains invalid octal digits (must be 0-7)"
        super().__init__(self.message)


class DivisionByZeroError(OctalCalculatorError):
    """Raised when division by zero is attempted"""
    def __init__(self, message="Division by zero is not allowed"):
        self.message = message
        super().__init__(self.message)


class SyntaxError(OctalCalculatorError):
    """Raised when expression has syntax errors"""
    def __init__(self, expression, position=None, message="Syntax error in expression"):
        self.expression = expression
        self.position = position
        if position is not None:
            self.message = f"{message} at position {position}: '{expression}'"
        else:
            self.message = f"{message}: '{expression}'"
        super().__init__(self.message)


class UndefinedVariableError(OctalCalculatorError):
    """Raised when an undefined variable is referenced"""
    def __init__(self, variable_name, message="Undefined variable"):
        self.variable_name = variable_name
        self.message = f"{message}: '{variable_name}'"
        super().__init__(self.message)


class UndefinedFunctionError(OctalCalculatorError):
    """Raised when an undefined function is called"""
    def __init__(self, function_name, message="Undefined function"):
        self.function_name = function_name
        self.message = f"{message}: '{function_name}'"
        super().__init__(self.message)


class ArgumentMismatchError(OctalCalculatorError):
    """Raised when function call has wrong number of arguments"""
    def __init__(self, function_name, expected, provided, message="Argument count mismatch"):
        self.function_name = function_name
        self.expected = expected
        self.provided = provided
        self.message = f"{message} in function '{function_name}': expected {expected}, got {provided}"
        super().__init__(self.message)


class RecursionDepthError(OctalCalculatorError):
    """Raised when recursion depth exceeds the limit"""
    def __init__(self, depth=1000, message="Maximum recursion depth exceeded"):
        self.depth = depth
        self.message = f"{message}: limit is {depth}"
        super().__init__(self.message)


class InvalidExpressionError(OctalCalculatorError):
    """Raised when expression structure is invalid"""
    def __init__(self, expression, message="Invalid expression"):
        self.expression = expression
        self.message = f"{message}: '{expression}'"
        super().__init__(self.message)
