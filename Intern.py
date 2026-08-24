class Intern:

    def __init__(self, name, id, stipend):
        self.name = name
        self.id = id
        self.stipend = stipend

    def getName(self):
        return self.name

    def getId(self):
        return self.id

    def getSalary(self):
        return self.stipend

    def printDetails(self):
        print(f'ID: {self.id} | Name: {self.name} | Salary: Rs {self.getSalary()}')        

    @staticmethod
    def main(self):
        ObjInter = Intern("Raj", 103, 15000)
        ObjInter.printDetails()

    