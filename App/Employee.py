from abc import ABC, abstractmethod

class Employee(ABC):

    def __init__(self, name, id, baseSalary):
        self.name = name
        self.id = id
        self._baseSalary = baseSalary

    def getName(self):
        return self.name

    def getId(self):
        return self.id

    def getBaseSalary(self):
        return self._baseSalary

    @abstractmethod
    def calculateSalary(self):
        pass

    @abstractmethod
    def getRole(self):
        pass

    def printDetails(self):
         print(f'ID: {self.id} | Name: {self.name} | Role: {self.getRole()} | Salary: Rs {self.getBaseSalary()}')

    def giveRaise(self, amount):
        if amount <= 0:
            return False

        self._baseSalary += amount
        return True