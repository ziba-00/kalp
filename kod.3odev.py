class Employee:
    def __init__(self, name, employee_id):
        self.name = name
        self.employee_id = employee_id

class FullTimeEmployee(Employee):
    def __init__(self, name, employee_id, annual_salary):
        super().__init__(name, employee_id)
        self.annual_salary = annual_salary

    def calculate_monthly_pay(self):
        return self.annual_salary / 12

class PartTimeEmployee(Employee):
    def __init__(self, name, employee_id, hourly_rate, hours_worked):
        super().__init__(name, employee_id)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_pay(self):
        return self.hourly_rate * self.hours_worked

femp1 = FullTimeEmployee(name="Elif", employee_id=101, annual_salary=150000)
femp2 = FullTimeEmployee("Ahmet", 102, 300000)
print("Full Time Eployees: ")
print(F"{femp1.name}, {femp1.employee_id}, {femp1.calculate_monthly_pay()}")
print(F"{femp2.name}, {femp2.employee_id}, {femp2.calculate_monthly_pay()}")

pemp1 = PartTimeEmployee("Ali", 111, 150, 40)
pemp2 = PartTimeEmployee("Ahmet", 222, 150, 50)
print("Part Time Eployees: ")
print(F"{pemp1.name}, {pemp1.employee_id}, {pemp1.calculate_pay()}")
print(F"{pemp2.name}, {pemp2.employee_id}, {pemp2.calculate_pay()}")