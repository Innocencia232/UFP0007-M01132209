import csv
from  equipment import Equipment, Laptop, ArduinoKit
FILENAME = "equipment.csv"

def show_all(equipment):
    for e in equipment :
        print(f"{e.get_equipmentName()}: {e.get_equipmentID()}: is due{e.get_dueDate()}")

def save_equipment(equipment, filename):
    with open(filename, "w", newline="")as f:
        writer = csv.writer(f)
        for e in equipment:
         writer.writerow(e.to_row())

def make_equipment(row):
    equipmentName,equipmentID,dueDate = row[1], row[2], row[3]
    if row[0].lower == "laptop":
        RAM, brandName = row[4], row[5]
        return Laptop(equipmentName, equipmentID, dueDate, RAM, brandName)
    elif row[0].lower == "arduinoKit":
        boardType, components = row[4], row[5]
        return ArduinoKit(equipmentName, equipmentID, dueDate, boardType, components)
    else:
        return Equipment(equipmentName, equipmentID, dueDate)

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

def ask(question,minimum,maximum):
    try:
        choice = int(input(question))
        if choice < minimum or choice > maximum:
            print("Invalid choice. Enter a number within the range.")
            return None
        return choice
    except ValueError:
        print("Invalid input. Please enter a number.")
        return None

def main():
    equipment = load_equipment(FILENAME) #load at the start

    while True:
        print("\n Lab Equipment Management System")
        print("1 View all 2 Search 0 Exit")

        choice = ask("Choice: ", 0, 2)
        if choice is None:
            continue
        if choice == 1:
            show_all(equipment)
        elif choice == 2:
            search_name = input("Enter equipment name: ")
            for e in equipment:
                if e.get_equipmentName() == search_name:
                    print(e.get_equipmentName())
                    print(e.get_equipmentID())
                    print(e.get_dueDate())
        elif choice == 0:
            save_equipment(equipment, FILENAME)
            print("equipment saved:", len(equipment))
            break

main()

