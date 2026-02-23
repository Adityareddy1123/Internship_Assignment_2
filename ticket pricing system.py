# Creating Ticket Pricing System

age = int(input("Enter the age of person: "))

# Age wise ticket pricing
if age < 3:
    price = 0
elif 3 <= age <= 12:
    price = 150
elif 13 <= age <= 59:
    price = 300
else:
    price = 200

print("Base price per ticket:", price)

# Day based discount
day = input("Enter the day of the week: ").lower()

if day in ["friday", "saturday", "sunday"]:
    discount = 0.20
    print("There is 20% discount")
else:
    discount = 0
    print("There is no discount")

# Number of tickets
number_of_tickets = int(input("Enter the number of tickets: "))

# Total price before discount
total_price = price * number_of_tickets

# Discount amount
discount_amount = total_price * discount

# Final total amount
total_amount = total_price - discount_amount

print("Total amount:", total_amount)