# Employee Management System (OOP + File + Dictionary)

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

employees = {}

try:
    for i in range(2):
        name = input("Enter employee name: ")
        salary = float(input("Enter salary: "))

        if salary < 0:
            raise ValueError("Salary cannot be negative")

        emp = Employee(name, salary)
        employees[name] = emp.salary

    # Save data to file
    with open("employees.txt", "w") as file:
        for name, salary in employees.items():
            file.write(f"{name}: {salary}\n")

    # Display employees
    print("\nEmployee Details:")

    for name, salary in employees.items():
        print(name, ":", salary)

    print("Data saved successfully!")

except ValueError as e:
    print("Invalid salary:", e)
