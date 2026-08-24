class Developer:

    def __init__(self, name, id, baseSalary, projectsCompleted):
        self.name = name
        self.id = id
        self.baseSalary = baseSalary
        self.projectsCompleted = projectsCompleted

    def getName(self):
        return self.name

    def getId(self):
        return self.id

    def getSalary(self):
        return self.baseSalary + (self.projectsCompleted * 500) # for an intern, salary = stipend, nothing extra

    def printDetails(self):
        print(f'ID: {self.id} | Name: {self.name} | Salary: Rs {self.getSalary()}')        

    @staticmethod
    def main(self):
        Objdev = Developer("Sam", 102, 40000, 6)
        Objdev.printDetails()

    