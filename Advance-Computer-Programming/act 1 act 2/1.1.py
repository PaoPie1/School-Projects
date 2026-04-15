from colorama import Fore, Style, init
from art import tprint

init(autoreset=True)
tprint("GRADE VALIDATOR")

grade = float(input("Input the Grade: "))

if grade >= 75:
  Status = Fore.GREEN + "PASSED"
else:
  Status = Fore.RED + "FAILED"

print(f"Final Evaluation: {Status}")

