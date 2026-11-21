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


