import numpy as np
import pandas as pd
import statistics as st


gabriel_arr = np.array([8, 10, 11, 16, 22, 99, 105])

#A1
print("A1")
print(f"gabriel_arr: {gabriel_arr}")
print(f"length of gabriel_arr: {len(gabriel_arr)}")
print("")

#A2
print("A2")
print(f"second element: {gabriel_arr[1]}")
print(f"second to the last element: {gabriel_arr[-2]}")
sums = gabriel_arr[0] + gabriel_arr[-1]
print(f"sum of the first and last element: {sums}")
print("")

#A3
print("A3")
print(f"index 2-4: {gabriel_arr[2:5]}")
print(f"step slicing: {gabriel_arr[::2]}")
print(f"reverse: {gabriel_arr[::-1]}")
print("")

#A4
print("A4")
karylle_arr = np.array([35, 90, 76, 89, 49])
print(f"original data type: {karylle_arr.dtype}")
print(f"{karylle_arr.astype(float)}")
karylle_arr = karylle_arr * 1.5
print(f"mutlipy to 1.5: {karylle_arr}")
print("")

#A5
print("A5")
for x in gabriel_arr:
  if x > 20:
    print(x, "is a High Score")
  else: 
    print(x, "is a Low Score")
print("")
print("")

#Part B
#B1
print("B1")
scores_william = pd.Series([80, 82, 89, 94, 68, 72])
print("display:")
print(scores_william)
print("")

print("highest value:")
print(scores_william.max())
print("")

print("average score:")
print(f"{scores_william.mean():.2f}")
print("")

print("greater than 80:")
print(scores_william[scores_william > 80])
print("")
print("")

#B2
print("B2")
data = {
  "Name" : ["Luna", "Kalix", "Via", "Kei"],
  "Age" : [21, 22, 20, 23],
  "Marks" : [88, 91, 85, 93]
}
espstudent_df = pd.DataFrame(data)
print("display")
print(espstudent_df)
print("")
print("Name and Marks:")
print(espstudent_df[["Name", "Marks"]])
print("")
print(espstudent_df[espstudent_df["Marks"] > 90])
print("")
print(espstudent_df.loc[[2, 0]])
print("")
print("")

#B3
print("B3")
print("adding status column:")
status = []
for x in espstudent_df["Marks"]:
  if x > 90:
    status.append("Exemplary")
  else:
    status.append("Passing")
espstudent_df["Status"] = status
print(espstudent_df)
print("")
print("")

#B4
print("B4")
IT1205 = np.arange(1,42,2)
print(f"array: {IT1205}")
print(f"number of elements: {len(IT1205)}")
if IT1205.sum() > 500:
  print(f"Target reached: {IT1205.sum()}")
else:
  print("Target not met")
print("")
print("")

#PartC
#C1
print("C1")

file_name = "gsot_records.csv"
cont = """
  Name,Course,Score
  Via,IT,90
  Larkin,CS,92
  Clea,IT,88
  Yanna,CS,95"""

with open(file_name, "w") as file:
  file.write(cont)

records_df = pd.read_csv("gsot_records.csv")
print("records:")
print(records_df)
print("")
print("column names:")
print(records_df.columns)
print("")

#C2
print("C2")
print("under IT:")
print(records_df[records_df["Course"]== "IT"])
print("")
print(records_df["Score"])
print("")
print("last two rows:")
print(records_df.tail(2))
print("")
print("average score:")
print(records_df["Score"].mean())