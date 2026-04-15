import csv
import os

file_name = "characters.csv"

def create():
    char = []
    id = input("Enter Character ID: ")
    name =  input("Enter Character Name: ")
    role = input("Enter Character Role: ")
    trait = input("Enter Character Trait: ")
    
    with open(file_name, 'a', newline="") as file:
      writer = csv.writer(file)
      writer.writerow([id,name,role,trait])

def view():
    if not os.path.exists(file_name):
      print("No characters yet. Input a character first.")
      return

    with open(file_name, 'r', newline="") as file:
      reader = csv.reader(file)
      for row in reader:
        print(f"ID: {row[0]}, Name: {row[1]}, Role: {row[2]}, Trait: {row[3]}")

def search():
    if not os.path.exists(file_name):
      print("No characters yet. Input a character first.")
      return
  

    sr_id = input("Enter Character ID: ")
    found = False
    
    with open(file_name, 'r', newline="") as file:
      reader = csv.reader(file)
      for row in reader:
        if sr_id == row[0]:
          print(f"Name: {row[1]}, Role: {row[2]}, Trait: {row[3]}")
          found = True
          break

      if not found:
        print("Character not found.")

def update():
  if not os.path.exists(file_name):
      print("No characters yet. Input a character first.")
      return
  
  sr_id = input("Enter Character ID: ")
  all_char = []
  found = False

  with open(file_name, 'r', newline="") as file:
    reader = csv.reader(file)
    for row in reader:
      if row[0] == sr_id:
        print("1. Update Name")
        print("2. Update Role")
        print("3. Update Trait")
        num = input("Enter the number to update: ")

        if num == "1":
          row[1] = input("Enter New Name: ")

        if num == "2":
          row[2] = input("Enter New Role: ")

        if num == "3":
          row[3] = input("Enter New Trait: ")
        found = True

      all_char.append(row)

  if found:
    with open(file_name, 'w', newline="") as file:
      writer = csv.writer(file)
      writer.writerows(all_char)
    print("Character Updated!")
  
  if not found:
    print("Character not found.")

def delete():
  if not os.path.exists(file_name):
    print("No characters yet. Input a character first.")
    return

  sr_id = input("Enter Character ID: ")
  found = False
  all_char = []

  with open(file_name, 'r', newline="") as file:
    reader = csv.reader(file)
    for row in reader:
      if row[0] != sr_id:
        all_char.append(row)
      else:
        found = True

  if found:
    with open(file_name, 'w', newline="") as file:
      writer = csv.writer(file)
      writer.writerows(all_char)
    print("Character Deleted!")
  else:
    print("Character not found.")
        

def main():
  while True:
    print("===== RAIN IN ESPAÑA CHARACTER SYSTEM =====")
    print("1. Add Character")
    print("2. View All Characters")
    print("3. Search Character")
    print("4. Update Character")
    print("5. Delete Character")
    print("6. Exit")
    print("============================================")
    choice = input("Enter the number of the command: ")

    if choice == "1":
      create()

    elif choice == "2":
      view()

    elif choice == "3":
      search()

    elif choice == "4":
      update()

    elif choice == "5":
      delete()

    elif choice == "6":
      print("Exiting... Goodbye!")
      break 

    else:
      print("Invalid choice")

if __name__ == "__main__":
  main()