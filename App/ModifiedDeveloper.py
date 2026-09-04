from Employee import Employee

class ModifiedDeveloper(Employee):
     
    def __init__(self, name, id, baseSalary, projectsCompleted): 
        super().__init__(name, id, baseSalary)
        self._projectsCompleted = projectsCompleted
    

    def calculateSalary(self):
        return self.getBaseSalary() + (self._projectsCompleted * 500)

    def getRole(self):
        return "Developer"
