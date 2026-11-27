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


class Laptop(Equipment):
    def __init__(self, equipmentName, equipmentID, dueDate, RAM, brandName):
        super().__init__(equipmentName, equipmentID, dueDate)

        self.__RAM = RAM
        self.__brandName = brandName

    def get_RAM(self):
        return self.__RAM

    def get_brandName(self):
        return self.__brandName


class ArduinoKit(Equipment):
    def __init__(self, equipmentName, equipmentID, dueDate, boardType, components):
        super().__init__(equipmentName, equipmentID, dueDate)

        self.__boardType = boardType
        self.__components = components

    def get_boardType(self):
        return self.__boardType 

    def get_components(self):
        return self.__components     