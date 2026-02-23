#creating number system functions
# Number System Functions

# Function to find factorial
def factorial(n):
    fact = 1
    for i in range(1, n+1):
        fact *= i
    return fact

# Function to check prime number
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

# Function to find nth Fibonacci number
def fibonacci(n):
    a = 0
    b = 1
    for i in range(n):
        c = a + b
        a = b
        b = c
    return a

# Function to find sum of digits
def sum_of_digits(n):
    total = 0
    while n > 0:
        total += n % 10
        n = n // 10
    return total

# Function to reverse a number
def reverse_number(n):
    rev = 0
    while n > 0:
        digit = n % 10
        rev = rev * 10 + digit
        n = n // 10
    return rev

# Function to check Armstrong number
def is_armstrong(n):
    temp = n
    power = len(str(n))
    total = 0
    while temp > 0:
        digit = temp % 10
        total += digit ** power
        temp = temp // 10
    if total == n:
        return True
    else:
        return False

# Function to find GCD
def gcd(a, b):
    while b != 0:
        temp = b
        b = a % b
        a = temp
    return a

# Function to find LCM
def lcm(a, b):
    return (a * b) // gcd(a, b)

# Function to check Perfect Number
def is_perfect_number(n):
    sum = 0
    for i in range(1, n):
        if n % i == 0:
            sum += i
    if sum == n:
        return True
    else:
        return False

# Menu Function
def math_menu():

    while True:

        print("\nNUMBER SYSTEM MENU")
        print("1. Factorial")
        print("2. Prime Check")
        print("3. Fibonacci")
        print("4. Sum of Digits")
        print("5. Reverse Number")
        print("6. Armstrong Number")
        print("7. GCD")
        print("8. LCM")
        print("9. Perfect Number")
        print("10. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 10:
            break

        elif choice == 1:
            n = int(input("Enter number: "))
            print("Factorial:", factorial(n))

        elif choice == 2:
            n = int(input("Enter number: "))
            print("Prime:", is_prime(n))

        elif choice == 3:
            n = int(input("Enter n value: "))
            print("Fibonacci:", fibonacci(n))

        elif choice == 4:
            n = int(input("Enter number: "))
            print("Sum of digits:", sum_of_digits(n))

        elif choice == 5:
            n = int(input("Enter number: "))
            print("Reversed number:", reverse_number(n))

        elif choice == 6:
            n = int(input("Enter number: "))
            print("Armstrong:", is_armstrong(n))

        elif choice == 7:
            a = int(input("Enter first number: "))
            b = int(input("Enter second number: "))
            print("GCD:", gcd(a, b))

        elif choice == 8:
            a = int(input("Enter first number: "))
            b = int(input("Enter second number: "))
            print("LCM:", lcm(a, b))

        elif choice == 9:
            n = int(input("Enter number: "))
            print("Perfect Number:", is_perfect_number(n))

# Calling the menu
math_menu()