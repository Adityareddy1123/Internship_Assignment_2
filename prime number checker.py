#creating a prime number checker
# PART 1: Check if a single number is prime

num = int(input("Enter a number: "))

if num <= 1:
    print(num, "is NOT a prime number")
elif num == 2:
    print(num, "is a PRIME number")
else:
    for i in range(2, num):
        if num % i == 0:
            print(num, "is NOT a prime number")
            break
    else:
        print(num, "is a PRIME number")


# PART 2: Find all prime numbers in a range

start = int(input("Enter start range: "))
end = int(input("Enter end range: "))

print("Prime numbers:", end=" ")

for num in range(start, end + 1):
    if num > 1:
        for i in range(2, num):
            if num % i == 0:
                break
        else:
            print(num, end=", ")