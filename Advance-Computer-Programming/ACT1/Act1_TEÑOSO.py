import random
import statistics
import datetime
import math
grade = []
for i in range(10):
  grd = random.randint(70, 100)
  grade.append(grd)
mean = statistics.mean
std = statistics.stdev
grd_std = std(grade)
grd_mean = mean(grade)
sqrt = math.sqrt
grd_sqrt = sqrt(grd_mean)
now = datetime.datetime.today()
today = now.strftime("%b %d, %Y")
time = now.strftime("%I:%M:%S %p")
print(f"List of grades: {grade}")
print("")
print(f"Computed Average: {grd_mean:.2f}")
print("")
print(f"The Standard Deviation: {grd_std:.2f}")
print("")
print(f"The Square Root of the Average: {grd_sqrt:.2f}")
print("")
print(f"The Current Time: {time}")
print("")
print(f"The Current Date: {today}")
