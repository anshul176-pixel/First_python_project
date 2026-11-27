
import math

history = []

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero!"
    return a / b

def power(a, b):
    return a ** b

def square_root(a):
    if a < 0:
        return "Error: Negative number!"
    return math.sqrt(a)

def percentage(a, b):
    return (a * b) / 100


def calculator():
    while True:
        print("\n===== PYTHON CALCULATOR =====")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Power (^)")
        print("6. Square Root (√)")
        print("7. Percentage (%)")
        print("8. View History")
        print("9. Clear History")
        print("0. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "0":
            print("Thank you for using calculator!")
            break

        if choice == "8":
            if history:
                print("\n--- Calculation History ---")
                for item in history:
                    print(item)
            else:
                print("No history available.")
            continue

        if choice == "9":
            history.clear()
            print("History cleared!")
            continue

        if choice not in ["1", "2", "3", "4", "5", "6", "7"]:
            print("Invalid choice! Try again.")
            continue

        try:
            num1 = float(input("Enter first number: "))

            if choice == "6":
                result = square_root(num1)
                expression = f"√{num1}"

            else:
                num2 = float(input("Enter second number: "))

                operations = {
                    "1": ("+", add),
                    "2": ("-", subtract),
                    "3": ("*", multiply),
                    "4": ("/", divide),
                    "5": ("^", power),
                    "7": ("%", percentage)
                }

                symbol, function = operations[choice]
                result = function(num1, num2)
                expression = f"{num1} {symbol} {num2}"

            print("Result:", result)

            if not isinstance(result, str):
                history.append(f"{expression} = {result}")

        except ValueError:
            print("Please enter valid numbers!")

        except OverflowError:
            print("Number is too large!")


calculator()
