import mymath


def main() -> None:
    while True:
        print("\n--- mymath Menu ---")
        print("1. Factorial")
        print("2. Check Prime")
        print("3. Reverse Number")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()
        if choice == "4":
            print("Exiting program.")
            break

        if choice not in {"1", "2", "3"}:
            print("Invalid choice. Please enter 1 to 4.")
            continue

        try:
            n = int(input("Enter an integer: "))
        except ValueError:
            print("Invalid input. Please enter a valid integer.")
            continue

        try:
            if choice == "1":
                print(f"Factorial of {n} = {mymath.factorial(n)}")
            elif choice == "2":
                print(f"{n} is prime: {mymath.is_prime(n)}")
            elif choice == "3":
                print(f"Reversed number of {n} = {mymath.reverse_number(n)}")
        except ValueError as err:
            print(err)


if __name__ == "__main__":
    main()