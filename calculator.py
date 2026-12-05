def calculate(a, op, b):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        if b == 0:
            return "Error: cannot divide by zero"
        return a / b
    if op == "%":
        return a % b
    if op == "**":
        return a ** b
    return "Error: invalid operator"


def main():
    print("Simple Calculator (type 'q' to quit)")
    print("Operators: +  -  *  /  %  **")
    while True:
        first = input("\nFirst number: ")
        if first.lower() == "q":
            break
        op = input("Operator: ")
        second = input("Second number: ")
        try:
            result = calculate(float(first), op, float(second))
            print("Result:", result)
        except ValueError:
            print("Error: enter valid numbers")


if __name__ == "__main__":
    main()
