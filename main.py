from  equipment import Equipment, Laptop, ArduinoKit

def show_all(equipment):
    for e in equipment :
        print(f"{e.get_equipmentName()}: {e.get_equipmentID()}: is due{e.get_dueDate()}")

def main():
    equipment = [
        Laptop("Dell laptop", "L225", (2026, 11, 29), "30GB", "Dell"), 
        ArduinoKit("Arduino kit", "A225", (2026, 11, 29), "Uno", "LEDS and resistors")
        ]

    while True:
        print("\n Lab Equipment Management System")
        print("1 View all 2 Search 0 Exit")

        choice = input("Choice: ")
        if choice == "1":
            show_all(equipment)
        elif choice == "2":
            search_name = input("Enter equipment name: ")
            for e in equipment:
                if e.get_equipmentName() == search_name:
                    print(e.get_equipmentName())
                    print(e.get_equipmentID())
        elif choice == "0":
            break
        else:
            print("Please choose 1, 2 or 0")


main()

