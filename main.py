import csv
from  equipment import Equipment, Laptop, ArduinoKit
FILENAME = "equipment.csv"

def show_all(equipment):
    for e in equipment :
        if e.get_dueDate() is None or str(e.get_dueDate()).strip() == "":
            due = "Available"
        else:
            due = "Borrowed - due " + str(e.get_dueDate())
        print(f"{e.get_equipmentName()}: {e.get_equipmentID()}: - {due} ")

def save_equipment(equipment, filename):
    with open(filename, "w", newline="")as f:
        writer = csv.writer(f)
        for e in equipment:
         writer.writerow(e.to_row())

def display_equipment(equipment_list):
    for e in equipment_list:
        if e.get_dueDate() is None:
            status = "Available"
        else:
            status = "Borrowed - due " + str(e.get_dueDate())
        print(f"{e.get_equipmentName()}: {e.get_equipmentID()}: - {status}")
        

def make_equipment(row):
    equipmentName,equipmentID,dueDate = row[1], row[2], row[3] or None
    if row[0].lower() == "laptop":
        RAM, brandName = row[4], row[5]
        return Laptop(equipmentName, equipmentID, dueDate, RAM, brandName)
    elif row[0].lower() == "arduinoKit":
        boardType, components = row[4], row[5]
        return ArduinoKit(equipmentName, equipmentID, dueDate, boardType, components)
    else:
        return Equipment(equipmentName, equipmentID, dueDate)

def add_equipment(equipment_list):
    print("\nAdd New Equipment")
    print("1. Laptop")
    print("2. Arduinokit")
    print("3. Other equipment")

    choice = input("Choose equipment type: ")
    equipmentName = input("Enter equipment name: ")
    equipmentID = input("Enter equipmentID: ")
    dueDate = input("Enter due date (YYYY-MM-DD) or leave blank: ")

    if dueDate == "":
        dueDate = None
    if choice == "1":
        RAM = input("Enter RAM: ")
        brandName = input("Enter brandName: ")
        new_equipment = Laptop(equipmentName, equipmentID, dueDate, RAM, brandName)

    elif choice == "2":
        boardType = input("Enter boardType: ")
        components = input("Enter components: ")
        new_equipment = ArduinoKit(equipmentName, equipmentID, dueDate, boardType, components)

    elif choice == "3":
        new_equipment = Equipment(equipmentName, equipmentID, dueDate)

    else:
        print("Invalid equipment Type.")
        return
    equipment_list.append(new_equipment)
    save_equipment(equipment_list, FILENAME)
    print("Equipment added successfully!")

def load_equipment(filename):
    equipment = []
    try:
     with open(filename, newline="")as f:
         for row in csv.reader(f):
             equipment.append(make_equipment(row))
    except(ValueError, IndexError):
        print("Invalid equipment data. Record could not be loaded")
    except FileNotFoundError:
        print("No saved equipment yet.")
    return equipment

def ask(prompt,minimum,maximum):
    while True:
        try:
          choice = input(prompt).strip()
          if choice == "":
            print("Please enter a choice.")
            continue
          choice = int(choice)
          if minimum <= choice <= maximum:
            return choice
          else:
            print("Invalid choice. Enter a number within the range.")

        except ValueError:
            print("Invalid input. Please enter a number.")
    
        

def main():
    equipment = load_equipment(FILENAME) #load at the start

    while True:
        print("\n Lab Equipment Management System")
        print("1. View all Equipment") 
        print("2. Search")
        print("3. Add Equipment")
        print("0. exit")

        choice = ask("choice: ", 0, 3)
        if choice is None:
            continue
        elif choice == 1:
            print("view all selected")
            show_all(equipment)
        elif choice == 2:
            search_name = input("Enter equipment name: ")
            found = False
            for e in equipment:

                if e.get_equipmentName().lower() == search_name.lower():
                    print(e.get_equipmentName())
                    print(e.get_equipmentID())
                    print(e.get_dueDate())
                    found = True
            if not found:
                print("Equipment not found")
        elif choice == 3:
            add_equipment(equipment)
        elif choice == 0:
            save_equipment(equipment, FILENAME)
            print("equipment saved:", len(equipment))
            break

main()

