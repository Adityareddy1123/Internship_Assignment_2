# Creating a Leap Year Checker

print("WELCOME TO LEAP YEAR CHECKER")

# Taking input from user
year = int(input("Enter the year: "))

# Checking leap year condition
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(year, "is a Leap Year")
else:
    print(year, "is not a Leap Year")
