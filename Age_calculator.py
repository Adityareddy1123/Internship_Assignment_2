#creating a age calculator
#asking user for birth day,month,year
Day=int(input("enter the day:"))
month=int(input("enter the month:"))
birth_year=int(input("enter the birth year:"))
print("day:",Day)
print("month:",month)
print("year:",birth_year)
#calculating the current age of the user
current_year=2026
current_age=current_year-birth_year
print("current age of the person:",current_age)
#calculating the age in months
age_in_months=current_age*12
print("age of the person in months:",age_in_months)
#calculating the age in days
age_in_days=current_age*365
print("age of person in days:",age_in_days)
#calculating the age in hours
age_in_hours=current_age*365*24
print("age of person in hours:",age_in_hours)
age_in_minutes=current_age*24*60*365
print("age of person in minutes:",age_in_minutes)
#years to reach hundred age
year_to_hundred=100-current_age
print("years to reach hundred:",year_to_hundred)



