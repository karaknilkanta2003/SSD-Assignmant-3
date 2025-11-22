"""
Comprehensive Test Cases for Octal Calculator
Tests all features: arithmetic, variables, functions, conditionals, edge cases, error handling
"""

from octal_calculator import OctalCalculator
from exceptions import *


def test_basic_arithmetic():
    """Test basic arithmetic operations"""
    print("\n" + "="*60)
    print("TEST: Basic Arithmetic Operations")
    print("="*60)
    
    calc = OctalCalculator()
    
    tests = [
        ("10 + 7", "17"),
        ("20 + 30", "50"),
        ("77 + 1", "100"),
        ("17 - 7", "10"),
        ("100 - 1", "77"),
        ("5 * 6", "36"),
        ("10 * 10", "100"),
        ("100 / 10", "10"),
        ("77 / 7", "11"),
        ("17 % 10", "7"),
        ("25 % 6", "3"),  # 21 % 6 = 3 in octal (21oct=17dec, 6oct=6dec, 17%6=5, 5dec=5oct) Fixed: 25oct=21dec, 21%6=3
        ("2 ^ 3", "10"),
        ("10 ^ 2", "100"),
        ("5 ^ 0", "1"),
    ]
    
    passed = 0
    for expr, expected in tests:
        try:
            result = calc.evaluate(expr)
            if result == expected:
                print(f"✓ {expr:20} = {result:10} (expected {expected})")
                passed += 1
            else:
                print(f"✗ {expr:20} = {result:10} (expected {expected})")
        except Exception as e:
            print(f"✗ {expr:20} raised {type(e).__name__}: {e}")
    
    print(f"\nPassed: {passed}/{len(tests)}")
    return passed == len(tests)


def test_pemdas_order():
    """Test PEMDAS order of operations"""
    print("\n" + "="*60)
    print("TEST: PEMDAS Order of Operations")
    print("="*60)
    
    calc = OctalCalculator()
    
    tests = [
        ("2 + 3 * 4", "16"),      # 2 + 12 = 14 (octal)
        ("10 * 5 + 3", "53"),     # 50 + 3 = 53
        ("2 ^ 3 * 4", "40"),      # 8 * 4 = 32 (octal 40)
        ("2 * 3 ^ 2", "22"),      # 2 * 9 = 18 (octal 22)
        ("(2 + 3) * 4", "24"),    # 5 * 4 = 20 (octal 24)
        ("10 / 2 + 3", "7"),      # 4 + 3 = 7
        ("10 + 10 / 2", "14"),    # 8 + 4 = 12 (octal 14)
    ]
    
    passed = 0
    for expr, expected in tests:
        try:
            result = calc.evaluate(expr)
            if result == expected:
                print(f"✓ {expr:25} = {result:10} (expected {expected})")
                passed += 1
            else:
                print(f"✗ {expr:25} = {result:10} (expected {expected})")
        except Exception as e:
            print(f"✗ {expr:25} raised {type(e).__name__}: {e}")
    
    print(f"\nPassed: {passed}/{len(tests)}")
    return passed == len(tests)


def test_nested_parentheses():
    """Test nested parentheses"""
    print("\n" + "="*60)
    print("TEST: Nested Parentheses")
    print("="*60)
    
    calc = OctalCalculator()
    
    tests = [
        ("((10 + 7))", "17"),
        ("(2 + (3 * 4))", "16"),
        ("((2 + 3) * (4 + 1))", "31"),
        ("(((10)))", "10"),
    ]
    
    passed = 0
    for expr, expected in tests:
        try:
            result = calc.evaluate(expr)
            if result == expected:
                print(f"✓ {expr:30} = {result:10} (expected {expected})")
                passed += 1
            else:
                print(f"✗ {expr:30} = {result:10} (expected {expected})")
        except Exception as e:
            print(f"✗ {expr:30} raised {type(e).__name__}: {e}")
    
    print(f"\nPassed: {passed}/{len(tests)}")
    return passed == len(tests)


def test_let_bindings():
    """Test LET variable bindings"""
    print("\n" + "="*60)
    print("TEST: LET Variable Bindings")
    print("="*60)
    
    calc = OctalCalculator()
    
    tests = [
        ("LET x = 10 IN x + 7", "17"),
        ("LET x = 5 IN x * x", "31"),
        ("LET x = 10 IN LET y = 7 IN x + y", "17"),
        ("LET x = 2 IN LET x = 3 IN x * x", "11"),  # Variable shadowing
        ("LET a = 10 IN LET b = 20 IN a * b", "200"),  # 8 * 16 = 128 in decimal = 200 in octal
    ]
    
    passed = 0
    for expr, expected in tests:
        try:
            result = calc.evaluate(expr)
            if result == expected:
                print(f"✓ {expr:45} = {result:10}")
                passed += 1
            else:
                print(f"✗ {expr:45} = {result:10} (expected {expected})")
        except Exception as e:
            print(f"✗ {expr:45} raised {type(e).__name__}")
    
    print(f"\nPassed: {passed}/{len(tests)}")
    return passed == len(tests)


def test_user_defined_functions():
    """Test user-defined recursive functions"""
    print("\n" + "="*60)
    print("TEST: User-Defined Functions")
    print("="*60)
    
    calc = OctalCalculator()
    
    # Define functions first
    calc.evaluate("DEF square(x) = x * x")
    calc.evaluate("DEF add(a, b) = a + b")
    
    tests = [
        ("square(5)", "31"),
        ("square(10)", "100"),
        ("add(10, 7)", "17"),
        ("add(square(2), square(3))", "15"),
    ]
    
    passed = 0
    for expr, expected in tests:
        try:
            result = calc.evaluate(expr)
            if result == expected:
                print(f"✓ {expr:35} = {result:10}")
                passed += 1
            else:
                print(f"✗ {expr:35} = {result:10} (expected {expected})")
        except Exception as e:
            print(f"✗ {expr:35} raised {type(e).__name__}")
    
    print(f"\nPassed: {passed}/{len(tests)}")
    return passed == len(tests)


def test_recursive_functions():
    """Test recursive function calls"""
    print("\n" + "="*60)
    print("TEST: Recursive Functions")
    print("="*60)
    
    calc = OctalCalculator()
    
    # Define recursive factorial-like function (sum of squares)
    calc.evaluate("DEF sum_squares(n) = IF n <= 0 THEN 0 ELSE n * n + sum_squares(n - 1)")
    
    tests = [
        ("sum_squares(0)", "0"),
        ("sum_squares(1)", "1"),
        ("sum_squares(2)", "5"),    # 1 + 4 = 5
        ("sum_squares(5)", "67"),  # 1 + 4 + 9 + 16 + 25 = 55 in decimal = 67 in octal
    ]
    
    passed = 0
    for expr, expected in tests:
        try:
            result = calc.evaluate(expr)
            if result == expected:
                print(f"✓ {expr:30} = {result:10}")
                passed += 1
            else:
                print(f"✗ {expr:30} = {result:10} (expected {expected})")
        except Exception as e:
            print(f"✗ {expr:30} raised {type(e).__name__}")
    
    print(f"\nPassed: {passed}/{len(tests)}")
    return passed == len(tests)


def test_conditionals():
    """Test IF-THEN-ELSE conditional expressions"""
    print("\n" + "="*60)
    print("TEST: Conditional Expressions")
    print("="*60)
    
    calc = OctalCalculator()
    
    tests = [
        ("IF 10 > 7 THEN 5 ELSE 3", "5"),
        ("IF 5 < 10 THEN 1 ELSE 0", "1"),
        ("IF 10 == 10 THEN 7 ELSE 5", "7"),
        ("IF 10 != 7 THEN 1 ELSE 0", "1"),
        ("IF 10 >= 10 THEN 5 ELSE 3", "5"),
        ("IF 7 <= 10 THEN 2 ELSE 4", "2"),
        ("IF 0 THEN 1 ELSE 2", "2"),  # 0 is falsy
        ("IF 5 THEN 1 ELSE 2", "1"),  # Non-zero is truthy
    ]
    
    passed = 0
    for expr, expected in tests:
        try:
            result = calc.evaluate(expr)
            if result == expected:
                print(f"✓ {expr:40} = {result:10}")
                passed += 1
            else:
                print(f"✗ {expr:40} = {result:10} (expected {expected})")
        except Exception as e:
            print(f"✗ {expr:40} raised {type(e).__name__}")
    
    print(f"\nPassed: {passed}/{len(tests)}")
    return passed == len(tests)


def test_nested_conditionals():
    """Test nested IF-THEN-ELSE"""
    print("\n" + "="*60)
    print("TEST: Nested Conditionals")
    print("="*60)
    
    calc = OctalCalculator()
    
    tests = [
        ("IF 10 > 5 THEN (IF 3 < 7 THEN 1 ELSE 2) ELSE 3", "1"),
        ("IF 0 THEN 1 ELSE IF 5 > 3 THEN 2 ELSE 3", "2"),
    ]
    
    passed = 0
    for expr, expected in tests:
        try:
            result = calc.evaluate(expr)
            if result == expected:
                print(f"✓ {expr:50} = {result}")
                passed += 1
            else:
                print(f"✗ {expr:50} = {result} (expected {expected})")
        except Exception as e:
            print(f"✗ {expr:50} raised {type(e).__name__}")
    
    print(f"\nPassed: {passed}/{len(tests)}")
    return passed == len(tests)


def test_combined_features():
    """Test combining all features together"""
    print("\n" + "="*60)
    print("TEST: Combined Features")
    print("="*60)
    
    calc = OctalCalculator()
    
    # Define function
    calc.evaluate("DEF max(a, b) = IF a > b THEN a ELSE b")
    
    tests = [
        ("LET x = 10 IN IF x > 5 THEN x + 2 ELSE x - 2", "12"),
        ("max(10, 7)", "10"),
        ("max(5, 12)", "12"),
        ("LET a = 5 IN LET b = 7 IN max(a, b)", "7"),
    ]
    
    passed = 0
    for expr, expected in tests:
        try:
            result = calc.evaluate(expr)
            if result == expected:
                print(f"✓ {expr:50} = {result}")
                passed += 1
            else:
                print(f"✗ {expr:50} = {result} (expected {expected})")
        except Exception as e:
            print(f"✗ {expr:50} raised {type(e).__name__}")
    
    print(f"\nPassed: {passed}/{len(tests)}")
    return passed == len(tests)


def test_octal_conversions():
    """Test octal to decimal and back conversions"""
    print("\n" + "="*60)
    print("TEST: Octal Conversions")
    print("="*60)
    
    calc = OctalCalculator()
    
    tests = [
        ("0", "0"),
        ("7", "7"),
        ("10", "10"),  # 8 in decimal
        ("77", "77"),  # 63 in decimal
        ("100", "100"),  # 64 in decimal
        ("777", "777"),  # 511 in decimal
    ]
    
    passed = 0
    for expr, expected in tests:
        try:
            result = calc.evaluate(expr)
            if result == expected:
                dec = calc.octal_to_decimal(result)
                print(f"✓ {expr:10} = {result:10} (decimal: {dec})")
                passed += 1
            else:
                print(f"✗ {expr:10} = {result:10} (expected {expected})")
        except Exception as e:
            print(f"✗ {expr:10} raised {type(e).__name__}")
    
    print(f"\nPassed: {passed}/{len(tests)}")
    return passed == len(tests)


def test_error_handling():
    """Test error handling and exceptions"""
    print("\n" + "="*60)
    print("TEST: Error Handling")
    print("="*60)
    
    calc = OctalCalculator()
    
    error_tests = [
        ("10 / 0", DivisionByZeroError),
        ("10 % 0", DivisionByZeroError),
        ("8 + 2", InvalidOctalError),  # 8 is not valid octal
        ("19 + 1", InvalidOctalError),  # 9 is not valid octal
        ("x + 1", UndefinedVariableError),
        ("foo(5)", UndefinedFunctionError),
        ("(10 + 5", SyntaxError),  # Mismatched parentheses
        ("", InvalidExpressionError),  # Empty expression
    ]
    
    # Test argument mismatch
    calc_func = OctalCalculator()
    calc_func.evaluate("DEF add(a, b) = a + b")
    error_tests.append(("add(5)", ArgumentMismatchError))
    error_tests.append(("add(5, 3, 2)", ArgumentMismatchError))
    
    passed = 0
    for expr, expected_error in error_tests:
        try:
            if expr == "add(5)" or expr == "add(5, 3, 2)":
                result = calc_func.evaluate(expr)
            else:
                result = calc.evaluate(expr)
            print(f"✗ {expr:30} should raise {expected_error.__name__} but returned {result}")
        except Exception as e:
            if isinstance(e, expected_error):
                print(f"✓ {expr:30} correctly raised {type(e).__name__}")
                passed += 1
            else:
                print(f"✗ {expr:30} raised {type(e).__name__} (expected {expected_error.__name__})")
    
    print(f"\nPassed: {passed}/{len(error_tests)}")
    return passed == len(error_tests)


def test_edge_cases():
    """Test edge cases"""
    print("\n" + "="*60)
    print("TEST: Edge Cases")
    print("="*60)
    
    calc = OctalCalculator()
    
    tests = [
        ("0 + 0", "0"),
        ("0 * 100", "0"),
        ("100 * 0", "0"),
        ("0 ^ 0", "1"),  # 0^0 = 1 by convention
        ("1 ^ 100", "1"),
        ("7 + 1", "10"),  # Carry in octal
        ("77 + 1", "100"),  # Multiple carries
    ]
    
    passed = 0
    for expr, expected in tests:
        try:
            result = calc.evaluate(expr)
            if result == expected:
                print(f"✓ {expr:25} = {result:10}")
                passed += 1
            else:
                print(f"✗ {expr:25} = {result:10} (expected {expected})")
        except Exception as e:
            print(f"✗ {expr:25} raised {type(e).__name__}")
    
    print(f"\nPassed: {passed}/{len(tests)}")
    return passed == len(tests)


def run_all_tests():
    """Run all test suites"""
    print("\n" + "="*60)
    print("OCTAL CALCULATOR - COMPREHENSIVE TEST SUITE")
    print("="*60)
    
    results = []
    
    results.append(("Basic Arithmetic", test_basic_arithmetic()))
    results.append(("PEMDAS Order", test_pemdas_order()))
    results.append(("Nested Parentheses", test_nested_parentheses()))
    results.append(("LET Bindings", test_let_bindings()))
    results.append(("User-Defined Functions", test_user_defined_functions()))
    results.append(("Recursive Functions", test_recursive_functions()))
    results.append(("Conditionals", test_conditionals()))
    results.append(("Nested Conditionals", test_nested_conditionals()))
    results.append(("Combined Features", test_combined_features()))
    results.append(("Octal Conversions", test_octal_conversions()))
    results.append(("Error Handling", test_error_handling()))
    results.append(("Edge Cases", test_edge_cases()))
    
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    
    passed_count = 0
    for name, passed in results:
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"{status:10} {name}")
        if passed:
            passed_count += 1
    
    print("="*60)
    print(f"Overall: {passed_count}/{len(results)} test suites passed")
    print("="*60)
    
    return passed_count == len(results)


if __name__ == "__main__":
    success = run_all_tests()
    exit(0 if success else 1)
