
import csv
import json
from pathlib import Path

from classes.employee import Employee
from classes.project import Project
from classes.manager import Manager


#  DATA FOLDER 

data_folder = Path("data")
data_folder.mkdir(exist_ok=True)

employees_file = data_folder / "employees.csv"
projects_file = data_folder / "projects.json"


#  EMPLOYEE OBJECTS 

print("=" * 40)
print("       EMPLOYEE PROFILE")
print("=" * 40)

employee1 = Employee(
    "EMP001", "Ahmed Khan", "ahmed@gmail.com",
    "Data Engineering", 80000, "Bahawalpur"
)

employee2 = Employee(
    "EMP002", "Ali Raza", "ali@gmail.com",
    "Python Development", 90000, "Dgk"
)

employee3 = Employee(
    "EMP003", "Sara Ahmed", "sara@gmail.com",
    "Data Analyst", 85000, "RYK"
)

employees = [employee1, employee2, employee3]


#  PROJECT OBJECTS 

print("=" * 40)
print("       PROJECT DETAILS")
print("=" * 40)

project1 = Project(
    "PRJ001", "Sales Dashboard", "Business insight",
    employee1, "2027-01-15", "Pending"
)

project2 = Project(
    "PRJ002", "Customer Data Analysis",
    "Analyze customer sales trends",
    employee1, "2027-01-15", "Pending"
)

project3 = Project(
    "PRJ003", "Python Automation",
    "Automation training",
    employee2, "2027-01-15", "Completed"
)

projects = [project1, project2, project3]


#  MANAGER 

manager1 = Manager(
    "MGR001", "Usman Ahmed", employees, projects
)

manager1.show_all_employees()
manager1.show_all_projects()
manager1.show_employee_report()


#  CSV EXPORT 

with open(employees_file, "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Employee_ID",
        "Name",
        "Email",
        "Department",
        "Salary",
        "City"
    ])

    for employee in employees:
        writer.writerow([
            employee.Employee_ID,
            employee.Name,
            employee.Email,
            employee.Department,
            employee.get_salary(),
            employee.City
        ])

print("Employee CSV saved successfully!")


# JSON EXPORT 

projects_data = []

for project in projects:

    project_info = {
        "Project_ID": project.project_id,
        "Project_Name": project.project_name,
        "Description": project.description,
        "Assigned_Employee_ID": project.assigned_employee.Employee_ID,
        "Deadline": project.deadline,
        "Status": project.status
    }

    projects_data.append(project_info)


with open(projects_file, "w") as file:
    json.dump(projects_data, file, indent=4)

print("Project JSON saved successfully!")


# JSON READING 

with open(projects_file, "r") as file:
    data = json.load(file)

print("=" * 40)
print("       SAVED PROJECTS")
print("=" * 40)

for project in data:

    print("Project ID   :", project["Project_ID"])
    print("Project Name :", project["Project_Name"])
    print("Description  :", project["Description"])
    print("Employee ID  :", project["Assigned_Employee_ID"])
    print("Deadline     :", project["Deadline"])
    print("Status       :", project["Status"])
    print("-" * 40)


#  CSV READING

with open(employees_file, "r", newline="") as file:

    reader = csv.DictReader(file)

    print("=" * 40)
    print("       SAVED EMPLOYEES")
    print("=" * 40)

    for employee in reader:

        print("Employee ID :", employee["Employee_ID"])
        print("Name        :", employee["Name"])
        print("Email       :", employee["Email"])
        print("Department  :", employee["Department"])
        print("Salary      :", employee["Salary"])
        print("City        :", employee["City"])
        print("-" * 40)


#  DATA VALIDATION 

def validate_employee(name, salary, email):

    try:
        if not name.strip():
            raise ValueError("Employee name is required!")

        if "@" not in email:
            raise ValueError("Invalid email address!")

        salary = float(salary)

        if salary <= 0:
            raise ValueError("Salary must be greater than zero!")

        print("Employee data is valid!")

    except (ValueError, TypeError, AttributeError) as error:
        print("Validation Error:", error)


validate_employee("Ahmed Khan", 80000, "ahmed@gmail.com")
validate_employee("", 80000, "ahmed@gmail.com")
validate_employee("Ali Raza", -5000, "ali@gmail.com")


#  SALARY UPDATE TEST 

print("=" * 40)
print("       SALARY UPDATE TEST")
print("=" * 40)

employee1.update_salary(100000)
employee1.update_salary(-5000)
employee1.update_salary("abc")


#  PROJECT STATUS TEST 

project1.update_status("In Progress")
project2.update_status("Completed")
project3.update_status("Cancelled")


print("=" * 40)
print("       PROGRAM COMPLETED")
print("=" * 40)
