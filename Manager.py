class Manager:

    def __init__(self, name, id, baseSalary, bonus):
        self.name = name
        self.id = id
        self.baseSalary = baseSalary
        self.bonus = bonus

    def getName(self):
        return self.name

    def getId(self):
        return self.id

    def getSalary(self):
        return self.baseSalary + self.bonus # for an intern, salary = stipend, nothing extra

    def printDetails(self):
        print(f'ID: {self.id} | Name: {self.name} | Salary: Rs {self.getSalary()}')        

    @staticmethod
    def main(self):
        Objdev = Manager("Ram", 101, 50000, 5000)
        Objdev.printDetails()

    