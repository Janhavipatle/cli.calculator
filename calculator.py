# calculator.py

# --- Functions for operations ---
def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error! Division by zero."
    return x / y


# --- Main calculator loop ---
def calculator():
    print("=== Simple CLI Calculator ===")
    print("Operations: + , - , * , /")
    print("Type 'exit' anytime to quit.\n")

    while True:
        num1 = input("Enter first number (or 'exit'): ").strip()
        if num1.lower() == "exit":
            print("Exiting calculator. Goodbye!")
            break

        try:
            num1 = float(num1)
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        op = input("Enter operation (+, -, *, /): ").strip()
        if op.lower() == "exit":
            print("Exiting calculator. Goodbye!")
            break

        num2 = input("Enter second number (or 'exit'): ").strip()
        if num2.lower() == "exit":
            print("Exiting calculator. Goodbye!")
            break

        try:
            num2 = float(num2)
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if op == "+":
            result = add(num1, num2)
        elif op == "-":
            result = subtract(num1, num2)
        elif op == "*":
            result = multiply(num1, num2)
        elif op == "/":
            result = divide(num1, num2)
        else:
            print("Invalid operation. Please choose +, -, *, /")
            continue

        print(f"Result: {result}\n")


if __name__ == "__main__":
    calculator()
