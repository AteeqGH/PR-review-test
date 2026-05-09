def add_numbers(a, b):
    # Intentional bug: should add, but subtracting
    return a - b

def divide_numbers(x, y):
    # Bad error handling: doesn't check for division by zero
    return x / y

def unused_function():
    # This function is never called
    pass

# Global variable that might not be used
PI = 3.14

# TODO: Implement proper error handling