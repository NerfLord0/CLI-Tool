from Employee import Employee
from ModifiedManager import ModifiedManager
from ModifiedDeveloper import ModifiedDeveloper
from ModifiedIntern import ModifiedIntern

class Main:
    _employees: list[Employee] = []

    @staticmethod
    def main():
        choice = 0
        while choice != 8:
            Main._printMenu()
            print("Enter choice: ")
            choice = Main._readInt()

            if choice == 1:
                Main._addManager()
            elif choice == 2:
                Main._addDeveloper()
            elif choice == 3:
                Main._addIntern()
            elif choice == 4:
                Main._showAllEmployees()
            elif choice == 5:
                Main._showTotalPayroll()
            elif choice == 6:
                Main._findEmployeeById()
            elif choice == 7:
                Main._giveRaise()
            elif choice == 8:
                print("Exiting... Bye")
            else:
                print("Invalid choice, try again.")

    @staticmethod
    def _printMenu():
        print("\n===== Employee Management =====")
        print("1. Add Manager")
        print("2. Add Developer")
        print("3. Add Intern")
        print("4. Show All Employees")
        print("5. Show Total Payroll")
        print("6. Find Employee by ID")
        print("7. Give Raise")
        print("8. Exit")

    @staticmethod
    def _addManager():
        name = input("Name: ")
        print("ID: ")
        emp_id = Main._readInt()
        print("Base Salary: ")
        salary = Main._readDouble()
        print("Bonus: ")
        bonus = Main._readDouble()
        Main._employees.append(ModifiedManager(name, emp_id, salary, bonus))
        print("Manager added!")

    @staticmethod
    def _addDeveloper():
        name = input("Name: ")
        print("ID: ")
        emp_id = Main._readInt()
        print("Base Salary: ")
        salary = Main._readDouble()
        print("Project Completed")
        projects = Main._readInt()
        Main._employees.append(ModifiedDeveloper(name, emp_id, salary, projects))
        print("Developer added!")

    @staticmethod    
    def _addIntern():
        name = input("Name: ")
        print("ID: ")
        emp_id = Main._readInt()
        print("Stipend: ")
        stipend = Main._readDouble()
        Main._employees.append(ModifiedIntern(name, emp_id, stipend))
        print("Intern added!")

    @staticmethod
    def _showAllEmployees():
        if not Main._employees:
            print("No employee added yet..")
            return

        for emp in Main._employees:
            emp.printDetails()

    @staticmethod
    def _showTotalPayroll():
        total = 0
        for emp in Main._employees:
            total += emp.calculateSalary()
        
        print(f"Total Payroll: Rs. {total}")

    @staticmethod
    def _findEmployeeById():
        print("Enter Employee ID: ")
        emp_id = Main._readInt()

        for emp in Main._employees:
            if emp.getId() == emp_id:
                emp.printDetails()
                return

        print("Employee not found.")

    @staticmethod
    def _giveRaise():
        print("Enter Employee ID: ")
        emp_id = Main._readInt()

        for emp in Main._employees:
            if emp.getId() == emp_id:
                print("Enter raise amount: ")
                amount = Main._readDouble()

                if emp.giveRaise(amount):
                    print(f"\nRaise applied. New salary for {emp.getName()}: "
                        f"{emp.getBaseSalary()}")
                else:
                    print("\nRaise amount must be positive. No changes made.")

                return

        print("Employee not found.")

    @staticmethod
    def _readInt():
        while True:
            try:
                return int(input())
            except ValueError:
                print("Please enter a valid integer.")

    @staticmethod
    def _readDouble():
        while True:
            try:
                return float(input())
            except ValueError:
                print("Please enter a valid number.")

if __name__ == "__main__":
    Main.main()