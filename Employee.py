import json

# =============== class Employee ===============
class Employee:
    
# =============== Dictionary to store employee data =============== 
    employee = {
        "ID" : [1,2,3],
        "Name" : ["Syeda Nimra Ali" , "Eman Azhar" , "Hadia Batool"],
        "Department" : ["IT" , "Finance" , "Accounting"],
        "Salary" : [250000 , 300000 , 150000],
        "Experience" : [2 , 1 , 4]
    }
    
# =============== Method to add employee data ===============    
    @classmethod
    def addEmployee(cls , name , department , salary , experience):
        id = len(cls.employee["ID"]) + 1
        cls.employee["ID"].append(id)
        cls.employee["Name"].append(name)
        cls.employee["Department"].append(department) 
        cls.employee["Salary"].append(salary)
        cls.employee["Experience"].append(experience)
        print("Your data added sucessfully")
     
# =============== Method to view employee data ===============           
    @classmethod    
    def viewEmployee(cls):
        print("\n")
        for i in range(len(cls.employee["Name"])):
            print(f'ID: {cls.employee["ID"][i]} | Name: {cls.employee["Name"][i]} | Department: {cls.employee["Department"][i]} | Salary: {cls.employee["Salary"][i]} | Experience: {cls.employee["Experience"][i]}')
      
# =============== Method to update employee data ===============               
    @classmethod
    def updateEmployee(cls , id , **kwargs):
        print("\n")
        if id in cls.employee["ID"]:
            i = cls.employee["ID"].index(id)
            for key , value in kwargs.items():
                if key in cls.employee:
                    cls.employee[key][i] = value
                     
# =============== Method to delete employee data ===============                       
    @classmethod  
    def deleteEmployee(cls , id):
        print("\n")
        if id in cls.employee["ID"]:
            i = cls.employee["ID"].index(id)
            for key in cls.employee:
                cls.employee[key].pop(i)
            print(f"Employee ID: {id} deleted successfully!")   
        else:
            print(f"Employee ID {id} not found!")
    
# =============== Method to search employee data ===============         
    @classmethod   
    def searchEmployee(cls , id):
        print("\n")
        if id in cls.employee["ID"]:
            i = cls.employee["ID"].index(id)
            print(f'ID: {cls.employee["ID"][i]}  Name: {cls.employee["Name"][i]} , Department: {cls.employee["Department"][i] } Salary: {cls.employee["Salary"][i]} Experience: {cls.employee["Experience"][i]}')
    
# =============== Method to save employee data ===============        
    @classmethod
    def saveEmployee(cls , filename="employee.json"):
        print("\n")
        with open(filename , "w") as f:
            json.dump(cls.employee , f)
            print(f"Employees save to {filename}")
            
# =============== Method to load employee data ===============            
    @classmethod
    def loadEmployee(cls , filename="employee.json"):
        try:
            with open(filename, "r") as f:
                cls.employee = json.load(f)
            print(f"Employees loaded from {filename}")
        except FileNotFoundError:
            print(f"No file found at {filename}. Starting fresh!")
           
# =============== Interface visible to user =============== 
while(True):
    print("\n \n  Welcome to Employee Management  System")
    print("1.Add Employee")
    print("2. View Employees")
    print("3. Update Employee")
    print("4. Delete Employee")
    print("5. Search Employee")
    print("6. Save Employees Data")
    print("7. Loads Employees Data")
    print("8. Exit \n ")
    choice = int((input("Enter your choice: ")))

    if(choice == 1):
        print("\n Enter data:")
        name = input("Enter your name: ")
        depart = input("Enter your department: ")
        salary = int(input("Enter your salary: "))
        experience = int(input("Enter your experience in years: "))
        Employee.addEmployee(name , depart , salary , experience)

    elif(choice == 2):
        Employee.viewEmployee()

    elif(choice == 3):
        emp_id = int(input("\n Enter employee id to update: ")) 
        kwargs = {}
        new_name = input("\n Enter new name (if don't want to change press enter): ")
        if new_name:
            kwargs["Name"] = new_name
        new_department = input("\n Enter new Department (if don't want to change press enter): ")
        if new_department:
            kwargs["Department"] = new_department
        new_salary = input("\n Enter new Salary (if don't want to change press enter): ")
        if new_salary:
            kwargs["Salary"] = int(new_salary)

        new_exp = input("\n Enter new Experience (if don't want to change press enter): ")
        if new_exp:
            kwargs["Experience"] = int(new_exp)

        if kwargs:
            Employee.updateEmployee(emp_id , **kwargs)
            print("Employee updated successfully!")
        else:
            print("No changes entered.")


    elif(choice == 4):
        emp_id = int(input("\n Enter Employee ID to delete: "))
        Employee.deleteEmployee(emp_id)

    elif(choice == 5):
        emp_id = int(input("\n Enter employee id to search employee: ")) 
        Employee.searchEmployee(emp_id) 

    elif(choice == 6):
        Employee.saveEmployee()

    elif(choice == 7):
        Employee.loadEmployee()

    elif(choice == 8):
        Employee.saveEmployee()
        print("\n Thanks for visiting!") 
        break 
    else:
        print("\n Invalid choice")