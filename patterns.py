def print_multiplication_grid(limit: int = 10) -> None:
    print(f"Multiplication Tables (1 to {limit}):\n")
    for i in range(1, limit + 1):
        for j in range(1, limit + 1):
            print(f"{i * j:4d}", end=" ")
        print()


def main() -> None:
    print_multiplication_grid(10)


if __name__ == "__main__":
    main()