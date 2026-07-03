from abc import ABC, abstractmethod

class Employee(ABC):
    def __init__(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.__salary = salary

    def show_details(self):
        print("\n----- EMPLOYEE DETAILS -----")
        print("Employee ID :", self.emp_id)
        print("Name        :", self.name)

    def show_salary(self):
        print("Salary      :", self.__salary)

    @abstractmethod
    def work(self):
        pass


class Developer(Employee):
    def work(self):
        print("Role        : Developer")
        print("Work        : Developing Software")


class Tester(Employee):
    def work(self):
        print("Role        : Tester")
        print("Work        : Testing Applications")


class Manager(Employee):
    def work(self):
        print("Role        : Manager")
        print("Work        : Managing Projects")


class HR(Employee):
    def work(self):
        print("Role        : HR")
        print("Work        : Managing Employees")


class Intern(Employee):
    def work(self):
        print("Role        : Intern")
        print("Work        : Learning and Assisting")


class Department:
    def __init__(self, dept_name):
        self.dept_name = dept_name

    def show_department(self):
        print("Department  :", self.dept_name)


class Project:
    def __init__(self, project_name):
        self.project_name = project_name

    def show_project(self):
        print("Project     :", self.project_name)


print("====================================")
print(" SOFTWARE COMPANY MANAGEMENT SYSTEM ")
print("====================================")

print("\nSelect Employee Role")
print("1. Developer")
print("2. Tester")
print("3. Manager")
print("4. HR")
print("5. Intern")

choice = int(input("\nEnter your choice: "))
emp_id = int(input("Enter Employee ID: "))

if choice == 1:
    emp = Developer(emp_id, "Deeksha", 50000)
    dept = Department("Software Development")
    proj = Project("Women Safety App")

elif choice == 2:
    emp = Tester(emp_id, "Arun", 40000)
    dept = Department("Quality Assurance")
    proj = Project("Testing Automation")

elif choice == 3:
    emp = Manager(emp_id, "Priya", 70000)
    dept = Department("Project Management")
    proj = Project("Client Delivery")

elif choice == 4:
    emp = HR(emp_id, "Karthik", 60000)
    dept = Department("Human Resources")
    proj = Project("Employee Management")

elif choice == 5:
    emp = Intern(emp_id, "Rahul", 15000)
    dept = Department("Training")
    proj = Project("Learning Program")

else:
    print("Invalid Choice")
    exit()

emp.show_details()
dept.show_department()
proj.show_project()
emp.work()

print("\nSalary Information : CONFIDENTIAL")

password = input("\nEnter HR Password to view salary: ")

if password == "hr123":
    emp.show_salary()
else:
    print("Access Denied!")
    print("Only HR can view salary.")

print("\nThank You for using the system!")