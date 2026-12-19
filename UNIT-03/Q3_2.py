# Unit 3 - Q3.2

class Employee:
    def __init__(self, emp_id, name, department, salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(self.emp_id, self.name, self.department,
              self.calculate_salary())


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, dept, salary, hra, da, bonus):
        super().__init__(emp_id, name, dept, salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, dept, rate, hours):
        super().__init__(emp_id, name, dept, 0)
        self.rate = rate
        self.hours = hours

    def calculate_salary(self):
        return self.rate * self.hours


class Intern(Employee):
    def __init__(self, emp_id, name, dept, stipend, attendance):
        super().__init__(emp_id, name, dept, stipend)
        self.attendance = attendance

    def calculate_salary(self):
        return self.base_salary * self.attendance / 100


employees = []

n = int(input("Enter number of employees: "))

for i in range(n):
    print("\n1.Full Time 2.Part Time 3.Intern")
    ch = int(input("Enter type: "))

    eid = input("Employee ID: ")
    name = input("Name: ")
    dept = input("Department: ")

    if ch == 1:
        salary = float(input("Basic salary: "))
        hra = float(input("HRA: "))
        da = float(input("DA: "))
        bonus = float(input("Bonus: "))
        obj = FullTimeEmployee(eid, name, dept, salary, hra, da, bonus)

    elif ch == 2:
        rate = float(input("Hourly rate: "))
        hours = float(input("Hours worked: "))
        obj = PartTimeEmployee(eid, name, dept, rate, hours)

    elif ch == 3:
        stipend = float(input("Stipend: "))
        attendance = float(input("Attendance percentage: "))
        obj = Intern(eid, name, dept, stipend, attendance)

    else:
        print("Invalid type")
        continue

    employees.append(obj)

print("\n--- MONTHLY PAYROLL ---")
total = 0

for emp in employees:
    emp.display_info()
    total += emp.calculate_salary()

print("Total expenditure:", total)
