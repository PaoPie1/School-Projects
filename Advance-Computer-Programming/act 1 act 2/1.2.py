from prettytable import PrettyTable
import matplotlib.pyplot as plt

table = PrettyTable()
table.field_names = ["Student Name", "Grade", "Status"]

names = []
grades = []

while True:
  stu_name = input("Enter the student's name (Enter \"done\" if you are finished): ")

  if stu_name.lower() == "done":
    break

  try:
    stu_grade = input("Enter the student's grade: ")
    stu_grade = float(stu_grade)

    if stu_grade >= 75:
      status = "PASSED"
    
    else: 
      status = "FAILED"

    table.add_row([stu_name, stu_grade, status])
    names.append(stu_name)
    grades.append(stu_grade)

  except ValueError:
    print("Please enter a number!")

if names:
  print(table)

  plt.bar(names, grades)

  plt.axhline(y=75, color='red', linestyle='--')
  plt.ylabel("Grades")
  plt.xlabel("Students")

  plt.title("Student Grade Tracker")
  plt.show()



