from Employee import Employee

class ModifiedIntern(Employee): 
    
    def __init__(self, name, id, stipend):
        super().__init__(name, id, stipend)

    def calculateSalary(self):
        return self.getBaseSalary() 

    def getRole(self):
        return "Intern"