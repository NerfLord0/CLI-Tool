from Employee import Employee

class ModifiedManager (Employee):

    def __init__(self, name, id, baseSalary, bonus):
        super().__init__(name, id, baseSalary)
        self.bonus = bonus

    def calculateSalary(self):
        return self.getBaseSalary() + self.bonus

    def getRole(self):
        return "Manager"