# Employee Table
employees = {
    101{"name":"Akshitha","hours":40,"leave": 2,"password":"12345"},
    102:{"name":"Chitti","hours":35,"leave": 1,"password":"123123"}
}
# Services
def register(name:str,hours:int,leave:int,password:str):
    pass
def login(emp_id:int,password:str)->bool:
    if emp_id in employees and password==employees[emp_id]["password"]:
        return True
    else:
        return False
# Daily Work Log
def daily_work_log(emp_id:int,worked_hours:int):
    employees[emp_id]["hours"]+=worked_hours
    return f"{worked_hours}hours added successfully."
# Working Hours Calculation
def working_hours(emp_id: int)->int:
    return employees[emp_id]["hours"]
# Leave Management
def leave_management(emp_id:int,leave_days:int):
    employees[emp_id]["leave"]+=leave_days
    return f"{leave_days}leave day(s) added successfully."
# Monthly Report
def monthly_report(emp_id:int):
    emp=employees[emp_id]
    return f"""
Employee ID:{emp_id}
Name:{emp['name']}
Total Hours:{emp['hours']}
Leave Days:{emp['leave']}
"""
# Logout
def logout():
    return "Thank you for using Employee Timesheet System."
# Main
if __name__ == "__main__":
    print("Welcome to Employee Timesheet System")
    print("1.Register\n2.Login")
    choice=int(input("Enter your choice:"))
    if choice==1:
        print("Registration Under Development")
    elif choice==2:
        emp_id=int(input("Enter Employee ID:"))
        password=input("Enter Password:")
        login_val=login(emp_id,password)
        while login_val:
            print("\nEmployee Services")
            print("1.Daily Work Log")
            print("2.Working Hours")
            print("3.Leave Management")
            print("4.Monthly Report")
            print("5.Logout")
            option=int(input("Enter your choice:"))
            if option==1:
                hours=int(input("Enter worked hours:"))
                print(daily_work_log(emp_id,hours))
            elif option==2:
                print("Total Working Hours:",working_hours(emp_id))
            elif option==3:
                leave=int(input("Enter leave days:"))
                print(leave_management(emp_id,leave))
            elif option==4:
                print(monthly_report(emp_id))
            elif option==5:
                print(logout())
                break
            else:
                print("Invalid choice.")
    else:
        print("Invalid choice.")