def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b


def main() -> None:
    while True:
        print("\n--- Simple Calculator ---")
        print("1-Add")
        print("2-Subtract")
        print("3-Multiply")
        print("4-Divide")
        print("5-Exit")

        choice = input("Enter your choice (1-5): ").strip()
        if choice == "5":
            print("Exiting calculator. Goodbye!")
            break

        if choice not in {"1", "2", "3", "4"}:
            print("Invalid choice. Please select an option from 1 to 5.")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter numeric values.")
            continue

        if choice == "1":
            print("Result:", add(num1, num2))
        elif choice == "2":
            print("Result:", subtract(num1, num2))
        elif choice == "3":
            print("Result:", multiply(num1, num2))
        elif choice == "4":
            print("Result:", divide(num1, num2))


if __name__ == "__main__":
    main()