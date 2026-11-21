class Equipment:
    def __init__(self, equipmentName, equipmentID, dueDate):
        self.equipmentName = equipmentName
        self.equipmentID = equipmentID
        self.dueDate = dueDate
        self.returned = True 

    def get_equipmentName(self):
        return self.equipmentName
    
    def get_equipmentID(self):
        return self.equipmentID

    def set_returned(self, status):
        if status == True or status == False:
            self.returned = status
            return True
        return False
    
    def check_overDue(self, today):
        if self. returned == False and self.dueDate < today:
            print(self.equipmentName, "is overdue")

equipment1= Equipment(155, "cannon printer", (2026, 11, 8))
print(equipment1.get_equipmentID())
print(equipment1.get_equipmentName())
print(equipment1.set_returned(False))
equipment1.check_overDue((2026, 11, 20))

class Laptop(Equipment):
    def __init__(self, equipmentName, equipmentID, dueDate, RAM, brandName):
        super().__init__(equipmentName, equipmentID, dueDate)

        self.RAM = RAM
        self.brandName = brandName

laptop1 = Laptop("Dell laptop", "L225", (2026, 11, 29), "30GB", "Dell" )
print(laptop1.equipmentName)
print(laptop1.equipmentID)
print(laptop1.dueDate)
print(laptop1. RAM)
print(laptop1.brandName)

class ArduinoKit(Equipment):
    def __init__(self, equipmentName, equipmentID, dueDate, boardType, components):
        super().__init__(equipmentName, equipmentID, dueDate)

        self.boardType = boardType
        self.components = components

arduinokit1 = ArduinoKit("Arduino kit", "A225", (2026, 11, 29), "Uno", "LEDS and resistors")
print(arduinokit1.equipmentName)
print(arduinokit1.equipmentID)
print(arduinokit1.dueDate)
print(arduinokit1.boardType)
print(arduinokit1.components)
arduinokit1.check_overDue((2026, 11, 21))



