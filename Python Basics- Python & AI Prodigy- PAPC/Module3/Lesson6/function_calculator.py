# ================================
# FUNCTION CALCULATOR
# ================================

# ---------- PART 1: four functions ----------
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


# ---------- MAIN PROGRAM (given to you) ----------
print("FUNCTION CALCULATOR")

# ---------- PART 2, 3 and 4: input, choose, errors ----------
try:
    first_number = float(input("Enter the first number: "))
    second_number = float(input("Enter the second number: "))
    operation = input("Choose add, subtract, multiply or divide: ").lower()

    if operation == "add":
        print(add(first_number, second_number))
    elif operation == "subtract":
        print(subtract(first_number, second_number))
    elif operation == "multiply":
        print(multiply(first_number, second_number))
    elif operation == "divide":
        print(divide(first_number, second_number))
    else:
        print("Unknown operation.")
except ValueError:
    print("Please enter numbers only.")
except ZeroDivisionError:
    print("You cannot divide by zero.")
finally:
    print("Thank you for using the function calculator.")