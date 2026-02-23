# creating a Factorial Calculator
n = int(input("enter the number:"))

count = 1
Factorial = 1

for i in range(1, n+1):
    Factorial = Factorial * i

print(Factorial)