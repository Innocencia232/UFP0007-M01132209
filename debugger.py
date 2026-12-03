from equipment import Equipment, Laptop, ArduinoKit

equipment =  [
    Laptop("HP laptop", "L155", None, "15GB", "HP"),
    Laptop("Dell laptop", "L225", (2026, 11, 29), "30GB", "Dell"),
    ArduinoKit("Arduino kit", "A778", "", "Uno", "LEDS and resistors"),
]

def show_all(equipment):
    for e in equipment :
        if e.get_dueDate() is None or str(e.get_dueDate()).strip() == "":
            due = "Available"
        else:
            due = "Borrowed - due " + str(e.get_dueDate())
        print(f"{e.get_equipmentName()}: {e.get_equipmentID()}: - {due} ")
