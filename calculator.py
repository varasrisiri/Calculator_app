# calculator.py

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError('Cannot divide by zero!')
    return a / b

def power(a, b):
    return a ** b

def modulo(a, b):
    if b == 0:
        raise ValueError('Cannot modulo by zero!')
    return a % b

# Map operations to functions
OPERATIONS = {
    '+': add,
    '-': subtract,
    '*': multiply,
    '/': divide,
    '**': power,
    '%': modulo
}

def calculate(a, operator, b):
    if operator not in OPERATIONS:
        raise ValueError(f'Unknown operator: {operator}')
    return OPERATIONS[operator](a, b)