"""
Octal Calculator - Evaluates mathematical expressions in octal (base-8) number system
Supports:
- Arithmetic operations: +, -, *, /, %, ^
- Variable bindings with LET syntax
- User-defined recursive functions with DEF syntax
- Conditional expressions with IF-THEN-ELSE
- PEMDAS order of operations
- Nested parentheses
"""

from exceptions import *


class OctalCalculator:
    """Main calculator class for evaluating octal expressions"""
    
    def __init__(self):
        self.functions = {}  # Store user-defined functions
        self.recursion_depth = 0
        self.max_recursion_depth = 1000
    
    def octal_to_decimal(self, octal_str):
        """Convert octal string to decimal integer - Manual implementation"""
        assert isinstance(octal_str, str), "Octal input must be a string"
        octal_str = octal_str.strip()
        
        # Validate octal digits
        for char in octal_str:
            if char not in '01234567':
                raise InvalidOctalError(octal_str)
        
        # Manual conversion from octal to decimal
        result = 0
        for char in octal_str:
            result = result * 8 + int(char)  # int(char) is OK for single digit conversion
        
        assert result >= 0, "Octal conversion should yield non-negative result"
        return result
    
    def decimal_to_octal(self, decimal_num):
        """Convert decimal integer to octal string - Manual implementation"""
        assert isinstance(decimal_num, int), "Decimal input must be an integer"
        
        if decimal_num == 0:
            return "0"
        
        # Handle negative numbers (should not occur in octal system per requirements)
        if decimal_num < 0:
            raise InvalidExpressionError(str(decimal_num), "Negative numbers not supported in octal")
        
        # Manual conversion from decimal to octal
        result = ""
        temp = decimal_num
        while temp > 0:
            result = str(temp % 8) + result
            temp //= 8
        
        assert all(c in '01234567' for c in result), "Octal conversion produced invalid digits"
        return result
    
    def tokenize(self, expression):
        """Tokenize the input expression into meaningful tokens"""
        assert isinstance(expression, str), "Expression must be a string"
        
        tokens = []
        i = 0
        keywords = {'LET', 'IN', 'DEF', 'IF', 'THEN', 'ELSE'}
        
        while i < len(expression):
            # Skip whitespace
            if expression[i].isspace():
                i += 1
                continue
            
            # Check for keywords
            if expression[i].isalpha():
                j = i
                while j < len(expression) and (expression[j].isalnum() or expression[j] == '_'):
                    j += 1
                token = expression[i:j]
                # Check if it's a keyword
                if token.upper() in keywords:
                    tokens.append(('KEYWORD', token.upper()))
                else:
                    tokens.append(('IDENTIFIER', token))
                i = j
            
            # Octal numbers
            elif expression[i].isdigit():
                j = i
                while j < len(expression) and expression[j].isdigit():
                    j += 1
                tokens.append(('NUMBER', expression[i:j]))
                i = j
            
            # Operators and punctuation
            elif expression[i] in '+-*/%^()=,<>!':
                # Check for two-character operators
                if i + 1 < len(expression):
                    two_char = expression[i:i+2]
                    if two_char in ['==', '!=', '<=', '>=']:
                        tokens.append(('OPERATOR', two_char))
                        i += 2
                        continue
                tokens.append(('OPERATOR', expression[i]))
                i += 1
            
            else:
                raise SyntaxError(expression, i, "Unexpected character")
        
        assert len(tokens) > 0 or len(expression.strip()) == 0, "Tokenization should produce tokens for non-empty input"
        return tokens
    
    def parse_and_evaluate(self, expression, variables=None):
        """Parse and evaluate an expression with given variable context"""
        if variables is None:
            variables = {}
        
        assert isinstance(variables, dict), "Variables must be a dictionary"
        
        tokens = self.tokenize(expression)
        if not tokens:
            raise InvalidExpressionError(expression, "Empty expression")
        
        result, _ = self.parse_expression(tokens, 0, variables)
        return result
    
    def parse_expression(self, tokens, pos, variables):
        """Parse expression handling LET, DEF, IF, and arithmetic"""
        assert 0 <= pos <= len(tokens), f"Position {pos} out of bounds"
        
        if pos >= len(tokens):
            raise SyntaxError("", None, "Unexpected end of expression")
        
        # Handle DEF
        if tokens[pos][0] == 'KEYWORD' and tokens[pos][1] == 'DEF':
            return self.parse_def(tokens, pos, variables)
        
        # Handle LET
        if tokens[pos][0] == 'KEYWORD' and tokens[pos][1] == 'LET':
            return self.parse_let(tokens, pos, variables)
        
        # Handle IF
        if tokens[pos][0] == 'KEYWORD' and tokens[pos][1] == 'IF':
            return self.parse_if(tokens, pos, variables)
        
        # Otherwise parse arithmetic expression
        return self.parse_arithmetic(tokens, pos, variables)
    
    def parse_def(self, tokens, pos, variables):
        """Parse DEF function definition"""
        assert tokens[pos][1] == 'DEF', "Expected DEF keyword"
        pos += 1
        
        # Get function name
        if pos >= len(tokens) or tokens[pos][0] != 'IDENTIFIER':
            raise SyntaxError("", None, "Expected function name after DEF")
        func_name = tokens[pos][1]
        pos += 1
        
        # Expect opening parenthesis
        if pos >= len(tokens) or tokens[pos] != ('OPERATOR', '('):
            raise SyntaxError("", None, "Expected '(' after function name")
        pos += 1
        
        # Parse parameters
        params = []
        while pos < len(tokens) and tokens[pos] != ('OPERATOR', ')'):
            if tokens[pos][0] != 'IDENTIFIER':
                raise SyntaxError("", None, "Expected parameter name")
            params.append(tokens[pos][1])
            pos += 1
            
            if pos < len(tokens) and tokens[pos] == ('OPERATOR', ','):
                pos += 1
        
        if pos >= len(tokens) or tokens[pos] != ('OPERATOR', ')'):
            raise SyntaxError("", None, "Expected ')' after parameters")
        pos += 1
        
        # Expect '='
        if pos >= len(tokens) or tokens[pos] != ('OPERATOR', '='):
            raise SyntaxError("", None, "Expected '=' after function signature")
        pos += 1
        
        # Parse function body (store tokens, don't evaluate yet)
        body_start = pos
        paren_depth = 0
        keyword_depth = 0
        
        while pos < len(tokens):
            if tokens[pos][0] == 'KEYWORD' and tokens[pos][1] in ['LET', 'IF', 'DEF']:
                keyword_depth += 1
            elif tokens[pos][0] == 'KEYWORD' and tokens[pos][1] == 'IN':
                if keyword_depth > 0:
                    keyword_depth -= 1
                else:
                    break
            elif tokens[pos] == ('OPERATOR', '('):
                paren_depth += 1
            elif tokens[pos] == ('OPERATOR', ')'):
                if paren_depth > 0:
                    paren_depth -= 1
                else:
                    break
            pos += 1
        
        body_tokens = tokens[body_start:pos]
        
        # Store function
        self.functions[func_name] = {
            'params': params,
            'body': body_tokens
        }
        
        # Return None (function definition doesn't return a value, just stores)
        # But we need to continue parsing if there's more
        return self.decimal_to_octal(0), pos
    
    def parse_let(self, tokens, pos, variables):
        """Parse LET variable binding"""
        assert tokens[pos][1] == 'LET', "Expected LET keyword"
        pos += 1
        
        # Get variable name
        if pos >= len(tokens) or tokens[pos][0] != 'IDENTIFIER':
            raise SyntaxError("", None, "Expected variable name after LET")
        var_name = tokens[pos][1]
        pos += 1
        
        # Expect '='
        if pos >= len(tokens) or tokens[pos] != ('OPERATOR', '='):
            raise SyntaxError("", None, "Expected '=' after variable name")
        pos += 1
        
        # Parse value expression (up to IN keyword)
        value_start = pos
        paren_depth = 0
        keyword_depth = 0
        
        while pos < len(tokens):
            if tokens[pos][0] == 'KEYWORD' and tokens[pos][1] in ['LET', 'IF', 'DEF']:
                keyword_depth += 1
            elif tokens[pos][0] == 'KEYWORD' and tokens[pos][1] == 'IN':
                if keyword_depth == 0:
                    break
                keyword_depth -= 1
            elif tokens[pos] == ('OPERATOR', '('):
                paren_depth += 1
            elif tokens[pos] == ('OPERATOR', ')'):
                if paren_depth > 0:
                    paren_depth -= 1
                else:
                    break
            pos += 1
        
        value_tokens = tokens[value_start:pos]
        if not value_tokens:
            raise SyntaxError("", None, "Expected expression after '='")
        
        # Evaluate value
        value, _ = self.parse_expression(value_tokens, 0, variables)
        
        # Expect IN keyword
        if pos >= len(tokens) or tokens[pos][1] != 'IN':
            raise SyntaxError("", None, "Expected 'IN' after LET binding")
        pos += 1
        
        # Create new variable scope
        new_variables = variables.copy()
        new_variables[var_name] = value
        
        # Parse and evaluate body expression
        body_start = pos
        body_tokens = tokens[body_start:]
        if not body_tokens:
            raise SyntaxError("", None, "Expected expression after 'IN'")
        
        result, _ = self.parse_expression(body_tokens, 0, new_variables)
        
        return result, len(tokens)
    
    def parse_if(self, tokens, pos, variables):
        """Parse IF-THEN-ELSE conditional expression"""
        assert tokens[pos][1] == 'IF', "Expected IF keyword"
        pos += 1
        
        # Parse condition (up to THEN)
        cond_start = pos
        paren_depth = 0
        
        while pos < len(tokens):
            if tokens[pos][0] == 'KEYWORD' and tokens[pos][1] == 'THEN' and paren_depth == 0:
                break
            elif tokens[pos] == ('OPERATOR', '('):
                paren_depth += 1
            elif tokens[pos] == ('OPERATOR', ')'):
                paren_depth -= 1
            pos += 1
        
        cond_tokens = tokens[cond_start:pos]
        if not cond_tokens:
            raise SyntaxError("", None, "Expected condition after IF")
        
        # Expect THEN
        if pos >= len(tokens) or tokens[pos][1] != 'THEN':
            raise SyntaxError("", None, "Expected 'THEN' after condition")
        pos += 1
        
        # Parse then-expression (up to ELSE)
        then_start = pos
        paren_depth = 0
        keyword_depth = 0
        
        while pos < len(tokens):
            if tokens[pos][0] == 'KEYWORD' and tokens[pos][1] in ['IF', 'LET', 'DEF']:
                keyword_depth += 1
            elif tokens[pos][0] == 'KEYWORD' and tokens[pos][1] == 'ELSE' and keyword_depth == 0 and paren_depth == 0:
                break
            elif tokens[pos][0] == 'KEYWORD' and tokens[pos][1] in ['THEN', 'IN']:
                if keyword_depth > 0:
                    keyword_depth -= 1
            elif tokens[pos] == ('OPERATOR', '('):
                paren_depth += 1
            elif tokens[pos] == ('OPERATOR', ')'):
                if paren_depth > 0:
                    paren_depth -= 1
                else:
                    break
            pos += 1
        
        then_tokens = tokens[then_start:pos]
        if not then_tokens:
            raise SyntaxError("", None, "Expected expression after THEN")
        
        # Expect ELSE
        if pos >= len(tokens) or tokens[pos][1] != 'ELSE':
            raise SyntaxError("", None, "Expected 'ELSE' after then-expression")
        pos += 1
        
        # Parse else-expression (rest of tokens or up to closing paren)
        else_start = pos
        else_tokens = tokens[else_start:]
        if not else_tokens:
            raise SyntaxError("", None, "Expected expression after ELSE")
        
        # Evaluate condition
        condition_result, _ = self.parse_comparison(cond_tokens, 0, variables)
        
        # Evaluate appropriate branch
        if condition_result:
            result, _ = self.parse_expression(then_tokens, 0, variables)
        else:
            result, _ = self.parse_expression(else_tokens, 0, variables)
        
        return result, len(tokens)
    
    def parse_comparison(self, tokens, pos, variables):
        """Parse comparison expressions"""
        # Parse left side
        left, pos = self.parse_arithmetic(tokens, pos, variables)
        
        # Check for comparison operator
        if pos < len(tokens) and tokens[pos][0] == 'OPERATOR' and tokens[pos][1] in ['==', '!=', '<', '>', '<=', '>=']:
            op = tokens[pos][1]
            pos += 1
            
            # Parse right side
            right, pos = self.parse_arithmetic(tokens, pos, variables)
            
            # Convert to decimal for comparison
            left_dec = self.octal_to_decimal(left)
            right_dec = self.octal_to_decimal(right)
            
            # Perform comparison
            if op == '==':
                result = left_dec == right_dec
            elif op == '!=':
                result = left_dec != right_dec
            elif op == '<':
                result = left_dec < right_dec
            elif op == '>':
                result = left_dec > right_dec
            elif op == '<=':
                result = left_dec <= right_dec
            elif op == '>=':
                result = left_dec >= right_dec
            
            return result, pos
        
        # If no comparison operator, treat as truthy/falsy
        return self.octal_to_decimal(left) != 0, pos
    
    def parse_arithmetic(self, tokens, pos, variables):
        """Parse arithmetic expression with PEMDAS"""
        return self.parse_addition(tokens, pos, variables)
    
    def parse_addition(self, tokens, pos, variables):
        """Parse addition and subtraction (lowest precedence)"""
        left, pos = self.parse_multiplication(tokens, pos, variables)
        
        while pos < len(tokens) and tokens[pos][0] == 'OPERATOR' and tokens[pos][1] in ['+', '-']:
            op = tokens[pos][1]
            pos += 1
            right, pos = self.parse_multiplication(tokens, pos, variables)
            
            # Convert to decimal, perform operation, convert back
            left_dec = self.octal_to_decimal(left)
            right_dec = self.octal_to_decimal(right)
            
            if op == '+':
                result_dec = left_dec + right_dec
            else:  # op == '-'
                result_dec = left_dec - right_dec
                if result_dec < 0:
                    raise InvalidExpressionError("", "Subtraction resulted in negative number")
            
            left = self.decimal_to_octal(result_dec)
        
        return left, pos
    
    def parse_multiplication(self, tokens, pos, variables):
        """Parse multiplication, division, and modulo"""
        left, pos = self.parse_exponentiation(tokens, pos, variables)
        
        while pos < len(tokens) and tokens[pos][0] == 'OPERATOR' and tokens[pos][1] in ['*', '/', '%']:
            op = tokens[pos][1]
            pos += 1
            right, pos = self.parse_exponentiation(tokens, pos, variables)
            
            # Convert to decimal, perform operation, convert back
            left_dec = self.octal_to_decimal(left)
            right_dec = self.octal_to_decimal(right)
            
            if op == '*':
                result_dec = left_dec * right_dec
            elif op == '/':
                if right_dec == 0:
                    raise DivisionByZeroError()
                result_dec = left_dec // right_dec  # Integer division
            else:  # op == '%'
                if right_dec == 0:
                    raise DivisionByZeroError()
                result_dec = left_dec % right_dec
            
            left = self.decimal_to_octal(result_dec)
        
        return left, pos
    
    def parse_exponentiation(self, tokens, pos, variables):
        """Parse exponentiation (highest precedence, right-associative)"""
        left, pos = self.parse_primary(tokens, pos, variables)
        
        if pos < len(tokens) and tokens[pos][0] == 'OPERATOR' and tokens[pos][1] == '^':
            pos += 1
            # Right-associative: recursively parse right side
            right, pos = self.parse_exponentiation(tokens, pos, variables)
            
            left_dec = self.octal_to_decimal(left)
            right_dec = self.octal_to_decimal(right)
            
            result_dec = left_dec ** right_dec
            left = self.decimal_to_octal(result_dec)
        
        return left, pos
    
    def parse_primary(self, tokens, pos, variables):
        """Parse primary expressions: numbers, variables, function calls, parentheses"""
        assert pos < len(tokens), "Unexpected end of expression in parse_primary"
        
        token = tokens[pos]
        
        # Number
        if token[0] == 'NUMBER':
            # Validate octal
            self.octal_to_decimal(token[1])  # Will raise exception if invalid
            return token[1], pos + 1
        
        # Variable or function call
        if token[0] == 'IDENTIFIER':
            name = token[1]
            pos += 1
            
            # Check if it's a function call
            if pos < len(tokens) and tokens[pos] == ('OPERATOR', '('):
                return self.parse_function_call(name, tokens, pos, variables)
            
            # Otherwise it's a variable
            if name not in variables:
                raise UndefinedVariableError(name)
            return variables[name], pos
        
        # Parenthesized expression
        if token == ('OPERATOR', '('):
            pos += 1
            # Find matching closing paren
            paren_depth = 1
            expr_start = pos
            
            while pos < len(tokens) and paren_depth > 0:
                if tokens[pos] == ('OPERATOR', '('):
                    paren_depth += 1
                elif tokens[pos] == ('OPERATOR', ')'):
                    paren_depth -= 1
                if paren_depth > 0:
                    pos += 1
            
            if paren_depth != 0:
                raise SyntaxError("", None, "Mismatched parentheses")
            
            expr_tokens = tokens[expr_start:pos]
            if not expr_tokens:
                raise SyntaxError("", None, "Empty parentheses")
            
            result, _ = self.parse_expression(expr_tokens, 0, variables)
            return result, pos + 1  # Skip closing paren
        
        raise SyntaxError("", None, f"Unexpected token: {token}")
    
    def parse_function_call(self, func_name, tokens, pos, variables):
        """Parse and evaluate function call"""
        if func_name not in self.functions:
            raise UndefinedFunctionError(func_name)
        
        func = self.functions[func_name]
        
        # Check recursion depth
        self.recursion_depth += 1
        if self.recursion_depth > self.max_recursion_depth:
            self.recursion_depth -= 1
            raise RecursionDepthError()
        
        assert tokens[pos] == ('OPERATOR', '('), "Expected '(' for function call"
        pos += 1
        
        # Parse arguments
        args = []
        while pos < len(tokens) and tokens[pos] != ('OPERATOR', ')'):
            # Find argument tokens (up to comma or closing paren)
            arg_start = pos
            paren_depth = 0
            
            while pos < len(tokens):
                if tokens[pos] == ('OPERATOR', '('):
                    paren_depth += 1
                elif tokens[pos] == ('OPERATOR', ')'):
                    if paren_depth == 0:
                        break
                    paren_depth -= 1
                elif tokens[pos] == ('OPERATOR', ',') and paren_depth == 0:
                    break
                pos += 1
            
            arg_tokens = tokens[arg_start:pos]
            if arg_tokens:
                arg_value, _ = self.parse_expression(arg_tokens, 0, variables)
                args.append(arg_value)
            
            if pos < len(tokens) and tokens[pos] == ('OPERATOR', ','):
                pos += 1
        
        if pos >= len(tokens) or tokens[pos] != ('OPERATOR', ')'):
            raise SyntaxError("", None, "Expected ')' after function arguments")
        pos += 1
        
        # Check argument count
        if len(args) != len(func['params']):
            self.recursion_depth -= 1
            raise ArgumentMismatchError(func_name, len(func['params']), len(args))
        
        # Create new variable scope with parameters bound to arguments
        func_variables = variables.copy()
        for param, arg in zip(func['params'], args):
            func_variables[param] = arg
        
        # Evaluate function body
        result, _ = self.parse_expression(func['body'], 0, func_variables)
        
        self.recursion_depth -= 1
        return result, pos
    
    def evaluate(self, expression):
        """Main entry point for evaluating expressions"""
        assert isinstance(expression, str), "Expression must be a string"
        
        try:
            result = self.parse_and_evaluate(expression.strip())
            assert isinstance(result, str), "Result must be an octal string"
            # Validate result is valid octal
            self.octal_to_decimal(result)
            return result
        except OctalCalculatorError:
            raise
        except Exception as e:
            raise InvalidExpressionError(expression, str(e))


def main():
    """Interactive REPL for octal calculator"""
    calc = OctalCalculator()
    
    print("=" * 60)
    print("OCTAL CALCULATOR")
    print("=" * 60)
    print("Evaluates mathematical expressions in octal (base-8)")
    print("\nFeatures:")
    print("  - Arithmetic: +, -, *, /, %, ^")
    print("  - Variables: LET <var> = <value> IN <expr>")
    print("  - Functions: DEF <name>(<params>) = <expr>")
    print("  - Conditionals: IF <cond> THEN <expr1> ELSE <expr2>")
    print("\nExamples:")
    print('  10 + 7           → "17"')
    print('  LET x = 10 IN x + 7  → "17"')
    print('  DEF square(x) = x * x')
    print('  square(5)        → "31"')
    print('  IF 10 > 7 THEN 5 ELSE 3  → "5"')
    print("\nType 'quit' or 'exit' to quit")
    print("=" * 60)
    
    while True:
        try:
            expr = input("\n>>> ").strip()
            
            if expr.lower() in ['quit', 'exit', 'q']:
                print("Goodbye!")
                break
            
            if not expr:
                continue
            
            result = calc.evaluate(expr)
            print(f'"{result}"')
            
        except OctalCalculatorError as e:
            print(f"Error: {e}")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()
