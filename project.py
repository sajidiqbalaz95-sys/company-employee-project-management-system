class Project:
    def __init__(self, project_id, project_name, description,
                 assigned_employee, deadline, status):

        self.project_id = project_id
        self.project_name = project_name
        self.description = description
        self.assigned_employee = assigned_employee
        self.deadline = deadline
        self.status = status

    def show_project(self):
        print("Project ID       :", self.project_id)
        print("Project Name     :", self.project_name)
        print("Description      :", self.description)
        print("Deadline         :", self.deadline)
        print("Status           :", self.status)
        print("Assigned Employee:", self.assigned_employee.Name)

    def update_status(self, new_status):
        if new_status in ["Pending", "In Progress", "Completed"]:
            self.status = new_status
            print("Status Updated Successfully!")
        else:
            print("Invalid Status!")
