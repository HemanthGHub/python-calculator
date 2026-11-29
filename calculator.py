from basic_ops import add, subtract, multiply, divide
from advanced_ops import power, square_root, percentage, modulus
from scientific_ops import sine, cosine, tangent, log10, natural_log, factorial

OPERATIONS = {
    "1": ("Add", add, 2),
    "2": ("Subtract", subtract, 2),
    "3": ("Multiply", multiply, 2),
    "4": ("Divide", divide, 2),
    "5": ("Power", power, 2),
    "6": ("Square root", square_root, 1),
    "7": ("Percentage (second % of first)", percentage, 2),
    "8": ("Modulus", modulus, 2),
    "9": ("Sine (degrees)", sine, 1),
    "10": ("Cosine (degrees)", cosine, 1),
    "11": ("Tangent (degrees)", tangent, 1),
    "12": ("Log base 10", log10, 1),
    "13": ("Natural log", natural_log, 1),
    "14": ("Factorial", factorial, 1),
}


def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def show_history(history):
    if not history:
        print("No calculations yet.")
        return
    print("\n--- History ---")
    for entry in history:
        print(entry)


def main():
    history = []
    while True:
        print("\n=== Python Calculator ===")
        for key, (name, _, _) in OPERATIONS.items():
            print(f"{key}. {name}")
        print("h. History")
        print("0. Exit")

        choice = input("Choose an option: ").strip()
        if choice == "0":
            print("Goodbye!")
            break
        if choice.lower() == "h":
            show_history(history)
            continue
        if choice not in OPERATIONS:
            print("Invalid choice. Try again.")
            continue

        name, operation, count = OPERATIONS[choice]
        numbers = [get_number("Enter first number: ")]
        if count == 2:
            numbers.append(get_number("Enter second number: "))
        try:
            result = operation(*numbers)
            print(f"Result: {result}")
            inputs = ", ".join(str(n) for n in numbers)
            history.append(f"{name}({inputs}) = {result}")
        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
