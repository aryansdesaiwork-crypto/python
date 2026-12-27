def calci(a, b, operator):
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/" and b == 0:
        return "Cannot divide by zero"
    elif operator == "/":
        return a / b
    else:
        return "Invalid operator"