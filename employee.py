
class Employee:
    def __init__(self, Employee_ID, Name, Email, Department, __salary, City):
        self.Employee_ID = Employee_ID
        self.Name = Name
        self.Email = Email
        self.Department = Department
        self.__salary = __salary
        self.City = City

    def show_profile(self):
        print("Employee ID:", self.Employee_ID)
        print("Name       :", self.Name)
        print("Email      :", self.Email)
        print("Department :", self.Department)
        print("Salary     :", self.__salary)
        print("City       :", self.City)

    def get_salary(self):
        return self.__salary

    def update_salary(self, new_salary):
        try:
            new_salary = float(new_salary)

            if new_salary <= 0:
                raise ValueError("Salary must be greater than zero!")

            self.__salary = new_salary
            print("Salary Updated Successfully!")

        except (ValueError, TypeError) as error:
            print("Invalid Salary:", error)
