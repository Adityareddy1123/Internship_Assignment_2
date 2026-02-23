#creating Calculator Functions
# Creating Calculator using Functions

# Function for addition
def add(a, b):
    return a + b

# Function for subtraction
def subtract(a, b):
    return a - b

# Function for multiplication
def multiply(a, b):
    return a * b

# Function for division (handling division by zero)
def divide(a, b):
    if b == 0:
        return "Division by zero is not possible"
    else:
        return a / b

# Function for modulus
def modulus(a, b):
    return a % b

# Function for power
def power(a, b):
    return a ** b

# Main calculator function
def calculator():

    while True:

        print("\nCALCULATOR MENU")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Modulus")
        print("6. Power")
        print("7. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 7:
            print("Calculator Closed")
            break

        # Taking input from user
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        if choice == 1:
            print("Result:", add(a, b))

        elif choice == 2:
            print("Result:", subtract(a, b))

        elif choice == 3:
            print("Result:", multiply(a, b))

        elif choice == 4:
            print("Result:", divide(a, b))

        elif choice == 5:
            print("Result:", modulus(a, b))

        elif choice == 6:
            print("Result:", power(a, b))

        else:
            print("Invalid choice")

# Calling the calculator function
calculator()