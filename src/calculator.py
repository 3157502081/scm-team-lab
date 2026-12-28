def add(a, b):
    return a + b

print("Add:", add(10, 5))

def subtract(a, b):
    return a - b

print("Subtract:", subtract(10, 5))

def multiply(a, b):
    return a * b

print("Multiply:", multiply(10, 5))

def divide(a, b):
    if b == 0:
        return "Error: cannot divide by zero"
    return a / b

print("Divide:", divide(10, 5))
print("Divide by zero:", divide(10, 0))
