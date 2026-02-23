#creating a grade calculator for students
#marks in subject1
subject1=int(input("enter the marks:"))
#marks in subject2
subject2=int(input("enter the marks:"))
#marks in subject3
subject3=int(input("enter the marks:"))
#marks in subject4
subject4=int(input("enter the marks:"))
#marks in subject5
subject5=int(input("enter the marks:"))
#total marks in all five subjects
marks_obtained=subject1+subject2+subject3+subject4+subject5
print("marks obtained:",marks_obtained)
total_marks=500
#calculating the percentage of the student
percentage=marks_obtained/total_marks*100
print("percentage of the student:",percentage)
#giving grades for the student
if percentage>=90:
          print("outstanding A+ grade")

          
if percentage<=89:
          print("excellent A grade")

if percentage<=79:
          print("good B grade")

if percentage<=69:
          print("average c grade")

if percentage<=59:
          print("pass D grade")

if percentage<50:
          print("fail")

#calculating result or pass
if percentage <=40:
          print("fail")
else:
          print("pass")
          



