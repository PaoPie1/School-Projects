import os
from colorama import Fore, init
import csv

init(autoreset=True)

interview_queue = []
id_count = 1

file_name = "applicant_list.csv"
file_exists = os.path.isfile(file_name)\

if file_exists:
  try:
    with open(file_name, "r") as file:
      lines = file.readlines()
      if len(lines) > 1:
        last_line = lines[-1]
        last_id = last_line.split(",")[0]
        id_count = int(last_id) + 1
        
  except (IOError, ValueError):
    id_count = 1



def add_applicant():
      global id_count
      print("\n=== ADD INTERVIEWEE ===")
      
      while True:
        name = input("Enter Name: ")
        
        if name.strip() == "":
          print(Fore.RED + "Name cannot be empty!")
          continue
        
        has_digits = False
        for char in name:
          if char.isdigit():
            has_digits = True
            break

        if has_digits:
            print(Fore.RED + "Name cannot contain a number!")
            continue
        
        break
        
      applicant_id = f"{id_count:03}"
      queue_number = len(interview_queue) + 1
      status = "Waiting"
      
      applicant = {
          "id": applicant_id,
          "name": name,
          "queue": queue_number,
          "status": status
      }

      interview_queue.append(applicant)
      id_count += 1

      print(Fore.MAGENTA + "\nInterviewee Added Successfully!")
      print(Fore.MAGENTA + f"ID: {applicant_id} | Name: {name} | Queue: {queue_number} | Status: {status}\n")

      try:
        with open(file_name, "a") as file:
          if os.path.getsize(file_name) == 0:
            file.write("ID,Name,Queue_Number,Status\n")

          line = f"{applicant_id},{name},{queue_number},{status}\n"
          file.write(line)

      except IOError:
        print(Fore.RED + "Error: Could not save csv file.")

def process_interview():
  pass

def display_all():
  pass

def search():
  pass

def update():
  pass

def save():
  pass

def main_menu():
  try:
    while True:
      print(Fore.GREEN + "=" * 25)
      print(Fore.GREEN + "     Interview Queue")
      print(Fore.GREEN + "=" * 25)
      print("1. Add Applicant")
      print("2. Process Applicant")
      print("3. Display All")
      print("4. Search")
      print("5. Update Applicant Information")
      print("6. Save To File")
      print("7. Exit")

      choice = input(Fore.GREEN + "Select an option (1-7): ")

      if choice == "1":
        add_applicant()

      elif choice == "2":
        process_interview()

      elif choice == "3":
        display_all()

      elif choice == "4":
        search()

      elif choice == "5":
        update()

      elif choice == "6":
        save()

      elif choice == "7":
        print(Fore.CYAN + "Exiting...")
        print(Fore.CYAN + "Goodbye!")
        break

      else:
        print(Fore.RED + "Invalid choice! Please enter a number from 1 to 7.")
  except Exception as e:
    print(Fore.RED + "===========SYSTEM ERROR===========")
    print(Fore.RED + "       Something went wrong: {e}")
    print(Fore.RED + "==================================")

if __name__ == "__main__":
  main_menu()