#creating a restuarant bill splitter
total_bill_amount=int(input("enter the amount:"))
number_of_persons=int(input("enter the number of persons:"))
tax_percentage=int(input("enter the tax percentage:"))
tip_percentage=int(input("enter the tip percentage:"))
#calculating the subtotal
sub_total=total_bill_amount
print("subtotal:",sub_total)
#calculating tax amount
tax_percentage=int(input("enter the value:"))
tax_amount=tax_percentage/100*sub_total
print("tax amount:",tax_amount)
#calculating the tip amount
tip_percentage=int(input("enter the value:"))
tip_amount=tip_percentage/100*sub_total
print("tip amount:",tip_amount)
#calculating the total bill
total_bill=sub_total+tax_amount+tip_amount
print("total bill:",total_bill)
#calculating amount per person
amount_per_person=total_bill/number_of_persons
print("amount per person:",amount_per_person)


