from basic_ops import add, subtract, multiply, divide
from scientific_ops import sine, cosine, tangent, log10, natural_log, factorial

OPERATIONS = {
    "1": ("Add", add, 2),
    "2": ("Subtract", subtract, 2),
    "3": ("Multiply", multiply, 2),
    "4": ("Divide", divide, 2),
    "5": ("Sine (degrees)", sine, 1),
    "6": ("Cosine (degrees)", cosine, 1),
    "7": ("Tangent (degrees)", tangent, 1),
    "8": ("Log base 10", log10, 1),
    "9": ("Natural log", natural_log, 1),
    "10": ("Factorial", factorial, 1),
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
