from basic_ops import add, subtract, multiply, divide
from advanced_ops import power, square_root, percentage, modulus

OPERATIONS = {
    "1": ("Add", add, 2),
    "2": ("Subtract", subtract, 2),
    "3": ("Multiply", multiply, 2),
    "4": ("Divide", divide, 2),
    "5": ("Power", power, 2),
    "6": ("Square root", square_root, 1),
    "7": ("Percentage (second % of first)", percentage, 2),
    "8": ("Modulus", modulus, 2),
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
        for key, (name, _, _) in OPERATIONS.items():
            print(f"{key}. {name}")
        print("0. Exit")

        choice = input("Choose an option: ").strip()
        if choice == "0":
            print("Goodbye!")
            break
        if choice not in OPERATIONS:
            print("Invalid choice. Try again.")
            continue

        _, operation, count = OPERATIONS[choice]
        numbers = [get_number("Enter first number: ")]
        if count == 2:
            numbers.append(get_number("Enter second number: "))
        try:
            result = operation(*numbers)
            print(f"Result: {result}")
        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
