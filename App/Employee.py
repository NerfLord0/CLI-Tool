from abc import ABC, abstractmethod

class Employee(ABC):

    def __init__(self, name, id, baseSalary):
        self.name = name
        self.id = id
        self.baseSalary = baseSalary

    def getName(self):
        return self.name

    def getId(self):
        return self.id

    def getBaseSalary(self):
        return self.baseSalary

    @abstractmethod
    def calculatesalary(self):
        pass

    @abstractmethod
    def getRole(self):
        pass

    def printDetails(self):
         print(f'ID: {self.id} | Name: {self.name} | Role: {self.getRole()} | Salary: Rs {self.getSalary()}')