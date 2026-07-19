def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def get_number(prompt):
    """Keep asking until the user types a valid number."""
    while True:
        value = input(prompt)
        try:
            return float(value)
        except ValueError:
            print("That's not a valid number. Try again.")


def get_operator():
    valid_ops = ["+", "-", "*", "/"]
    while True:
        op = input("Choose an operation (+, -, *, /): ").strip()
        if op in valid_ops:
            return op
        print("Invalid operator. Please choose one of +, -, *, /")


def calculate(a, op, b):
    if op == "+":
        return add(a, b)
    elif op == "-":
        return subtract(a, b)
    elif op == "*":
        return multiply(a, b)
    elif op == "/":
        return divide(a, b)


def main():
    print("=== CLI Calculator ===")
    print("Type 'quit' at any time to exit.\n")

    while True:
        first_input = input("\nEnter first number (or 'quit' to exit): ")
        if first_input.lower() == "quit":
            print("Goodbye!")
            break

        try:
            a = float(first_input)
        except ValueError:
            print("That's not a valid number. Try again.")
            continue

        op = get_operator()
        b = get_number("Enter second number: ")

        try:
            result = calculate(a, op, b)
            print(f"Result: {a} {op} {b} = {result}")
        except ValueError as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()