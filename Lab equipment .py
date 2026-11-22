class Equipment:
    def __init__(self, equipmentName, equipmentID, dueDate):
        self.__equipmentName = equipmentName
        self.__equipmentID = equipmentID
        self.__dueDate = dueDate
        self.__returned = True 

    def get_equipmentName(self):
        return self.__equipmentName
    
    def get_equipmentID(self):
        return self.__equipmentID

    def get_dueDate(self):
        return self.__dueDate

    def set_returned(self, status):
        if status == True or status == False:
            self.__returned = status
            return True
        return False
    
    def check_overDue(self, today):
        if self.__returned == False and self.__dueDate < today:
            print(self.__equipmentName, "is overdue")

equipment1= Equipment("cannon printer", 155, (2026, 11, 8))
print(equipment1.get_equipmentID())
print(equipment1.get_equipmentName())
print(equipment1.set_returned(False))
equipment1.check_overDue((2026, 11, 20))

class Laptop(Equipment):
    def __init__(self, equipmentName, equipmentID, dueDate, RAM, brandName):
        super().__init__(equipmentName, equipmentID, dueDate)

        self.__RAM = RAM
        self.__brandName = brandName

    def get_RAM(self):
        return self.__RAM

    def get_brandName(self):
        return self.__brandName

laptop1 = Laptop("Dell laptop", "L225", (2026, 11, 29), "30GB", "Dell" )
print(laptop1.get_equipmentName())
print(laptop1.get_equipmentID())
print(laptop1.get_dueDate())
print(laptop1.get_RAM())
print(laptop1.get_brandName())

class ArduinoKit(Equipment):
    def __init__(self, equipmentName, equipmentID, dueDate, boardType, components):
        super().__init__(equipmentName, equipmentID, dueDate)

        self.__boardType = boardType
        self.__components = components

    def get_boardType(self):
        return self.__boardType 

    def get_components(self):
        return self.__components 

arduinokit1 = ArduinoKit("Arduino kit", "A225", (2026, 11, 29), "Uno", "LEDS and resistors")
print(arduinokit1.get_equipmentName())
print(arduinokit1.get_equipmentID())
print(arduinokit1.get_dueDate())
print(arduinokit1.get_boardType())
print(arduinokit1.get_components())
arduinokit1.check_overDue((2026, 11, 21))

equipment =  [
    Equipment("cannon printer", 155, (2026, 11, 8)),
    Laptop("Dell laptop", "L225", (2026, 11, 29), "30GB", "Dell"),
    ArduinoKit("Arduino kit", "A225", (2026, 11, 29), "Uno", "LEDS and resistors"),
]
for e in equipment:
    print(f"{e.get_equipmentName()}: {e.get_equipmentID()} - is due: {e.get_dueDate()} ")

    def find_equipment(equipment, equipmentName):
        for e in equipment:
            if e.get_equipmentName().lower() == equipmentName.lower():
               return e
        return None

    found = find_equipment(equipment, "Dell laptop")
    if found is None:
        print("Not found")
    else:
      print(f"Found: {found.get_equipmentName()}: {found.get_equipmentID()} -is due: {found.get_dueDate()}")
        


 




