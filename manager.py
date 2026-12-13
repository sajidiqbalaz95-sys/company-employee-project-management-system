class Manager:
    def __init__(self, manager_id, manager_name, employees, projects):
        self.manager_id = manager_id
        self.manager_name = manager_name
        self.employees = employees
        self.projects = projects

    def show_all_employees(self):
        print("=" * 40)
        print("ALL EMPLOYEES")
        print("=" * 40)

        for employee in self.employees:
            employee.show_profile()

    def show_all_projects(self):
        print("=" * 40)
        print("ALL PROJECTS")
        print("=" * 40)

        for project in self.projects:
            project.show_project()

    def show_employee_report(self):
        print("=" * 40)
        print("EMPLOYEE PROJECT REPORT")
        print("=" * 40)

        for employee in self.employees:
            print("\nEmployee:", employee.Name)
            count = 0

            for project in self.projects:
                if project.assigned_employee == employee:
                    count += 1
                    print(count, project.project_name, "-", project.status)

            print("Assigned Projects:", count)
            print("-" * 40)
