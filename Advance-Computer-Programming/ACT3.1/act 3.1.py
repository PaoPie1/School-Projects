import numpy as np
import pandas as pd

#A1
print("A1")
numbers = np.array([9, 18, 27, 36, 45, 54, 63])

print(f"numbers: {numbers}")
print(f"length of numbers: {len(numbers)}")
print("")

#A2
print("A2")
print(f"second element: {numbers[1]}")
print(f"second to the last element: {numbers[-2]}")
print(f"middle element: {numbers[3]}")
print("")

#A3
print("A3")
great_15 = numbers[numbers > 15]
print(f"greater than 15: {great_15}")
print(f"even index positions: {numbers[::2]}")
print("")

#A4
print("A4")
a4_array = np.array([1, 3, 5, 7, 9])
print(a4_array.dtype)
a4_array_float = a4_array.astype(float)
a4_multi = a4_array_float * 2.5
print(a4_multi, a4_multi.dtype)
print("")

#B1
print("B1")
scr = [75, 82, 95, 89]
stu = ["A", "B", "C", "D"]

disp = pd.Series(scr, stu)
print("Series:")
print(disp)
print(f"grade of student C: {disp["C"]}")
print(f"highest score: {disp.max()}")
print("")

#B2
print("B2")
info = {
  "ID": [1, 2, 3, 4],
  "Name": ["Kalix", "Luna", "Arkins", "Amethyst"],
  "Year": [1, 2, 1, 3],
  "Grade": [87, 90, 85, 92]
}
gsot_students = pd.DataFrame(info)
print("data:")
print(gsot_students)
print("")
print("Name and Grade:")
print(gsot_students[["Name", "Grade"]])
print("")
print("students Year 1")
print(gsot_students[gsot_students["Year"] == 1])
print("")
print("students Grade >= 90")
print(gsot_students[gsot_students["Grade"] >= 90])
print("")

#C1
print("C1")
df_records = pd.read_csv("records.csv")
print(df_records)

#C2
print("C2")
print("students under IT course: ")
print(df_records[df_records["Course"]== "IT"])
print("")
print("Name and Score: ")
print(df_records[["Name", "Score"]])
print("")
print(f"average score: {df_records["Score"].mean()}")
print("")
print(f"highest scoring student: {df_records["Score"].idxmax()}")
print("")
print(f"total number of students: {len(df_records)}")