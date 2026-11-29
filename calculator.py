from basic_ops import add, subtract, multiply, divide

OPERATIONS = {
    "1": ("Add", add),
    "2": ("Subtract", subtract),
    "3": ("Multiply", multiply),
    "4": ("Divide", divide),
}


def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def main():
    while True:
        print("\n=== Python Calculator ===")
        for key, (name, _) in OPERATIONS.items():
            print(f"{key}. {name}")
        print("0. Exit")

        choice = input("Choose an option: ").strip()
        if choice == "0":
            print("Goodbye!")
            break
        if choice not in OPERATIONS:
            print("Invalid choice. Try again.")
            continue

        a = get_number("Enter first number: ")
        b = get_number("Enter second number: ")
        try:
            result = OPERATIONS[choice][1](a, b)
            print(f"Result: {result}")
        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
