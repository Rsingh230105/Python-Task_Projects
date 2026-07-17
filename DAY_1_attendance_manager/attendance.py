import json

# Read attendance
try:
    with open("attendance.json", "r") as f:
        d = json.load(f)
except FileNotFoundError:
    d = {}

print(d)

employee_list = ['Ram','Nanu',"Saksham",'Arnav',"Jatin","Amit"]
d = {} ## Attendance marked with name 
total_employee = len(employee_list)

def mark_attendance():

    name = input("Enter your name: ").title()

    # Check employee exists or not
    if name not in employee_list:
        print("Employee Not Found")
        return

    # Check attendance already marked
    if name in d:
        print(f"Attendance already marked for {name} as {d[name]}")

        while True:
            choice = input("Do you want to update it? (Y/N): ").strip().lower()

            if choice == 'y':
                a = input("Attendance (P/A): ").strip().lower()

                if a == 'p':
                    d[name] = "Present"
                    print("Attendance updated successfully")

                elif a == 'a':
                    d[name] = "Absent"
                    print("Attendance updated successfully")

                else:
                    print("Invalid attendance input")

                break

            elif choice == 'n':
                print("No changes made")
                break

            else:
                print("Please enter Y or N")

    else:
        # New attendance marking
        a = input("Attendance (P/A): ").strip().lower()

        if a == 'p':
            d[name] = "Present"
            print("Attendance marked successfully")

        elif a == 'a':
            d[name] = "Absent"
            print("Attendance marked successfully")

        else:
            print("Invalid attendance input")

    print(d)
    
    
def view_attendance():
        name = input("Enter your name:").title()
        if name in d:
            print(f"{name} is {d[name]}")
        else:
            print("Employee not found")


def search_employee():
        name = input("Enter employee name:").title()
        if name in employee_list:
            print(f"{name} is present in the employee list")
        else:
            print(f"{name} is not present in the employee list")
            
def add_employee():
    name = input("Enter employee name:").title()
    if name in employee_list:
        print("Employee already exists")
        return
    
    employee_list.append(name)
    print(employee_list)
    print()
    print(f"{name} is added to the employee list")
    
def remove_employee():
    name = input("Enter employee name:").title()
    if name in employee_list:
        employee_list.remove(name)
        print(employee_list)
        print("Employee removed:", name)
    else:
        print("Employee not found")

def attendance_summary():
    
    print("============ Attendance Summary ============")
    
    print(f"Total Employees: {total_employee}")
    
    present_count = sum(1 for status in d.values() if status == 'Present')
    print(f"Total Present: {present_count}")
    
    absent_count = sum(1 for status in d.values() if status == 'Absent')
    print(f"Total Absent: {absent_count}")
    
    not_marked = total_employee - (present_count + absent_count)
    print(f"Total Not Marked: {not_marked}")
    
    try:
       p = (present_count/total_employee)*100
    except ZeroDivisionError:
        print("No employees marked")
    else:
        print("Attendance Percentage:", p ,"%")
    finally:
        print("succesfully executed")
    
    not_marked_name = [name for name in employee_list if name not in d.keys()]
    
    print("Attendance Not marked Employees:",not_marked_name)
    
    print("Employee","      ", "Status")
    print()
    for name, status in d.items():
        print(name,"        ",status)
        
while True:
    
    ch =input("""Enter your choice:
                1. Mark Attendance
                2. View Attendance
                3. Search Employee
                4. Exit
                5. Add Employee
                6. Remove Employee
                7. Attendance  Summary
                """)

        
    if ch == '1':
        mark_attendance()
    elif ch == '2':
        view_attendance()
    elif ch == '3':
        search_employee()
    elif ch == '4':
        break
    elif ch == '5':
        add_employee()
    elif ch == '6':
        remove_employee()
    elif ch == '7':
        attendance_summary()
    else:
        print("Invalid choice")
        
print("file loaded")


# Save attendance
with open("attendance.json", "w") as f:
    json.dump(d, f, indent=4)

4