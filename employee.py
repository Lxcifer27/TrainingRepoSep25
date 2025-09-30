import mysql.connector
import csv

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="abc"
    )

def add_employee():
    name = input("Enter name: ")
    age = int(input("Enter age: "))
    dept = input("Enter department: ")
    salary = float(input("Enter salary: "))

    conn = get_connection()
    cursor = conn.cursor()
    query = "INSERT INTO employees (name, age, department, salary) VALUES (%s, %s, %s, %s)"
    cursor.execute(query, (name, age, dept, salary))
    conn.commit()
    conn.close()
    print("Employee added successfully!")

def view_employees():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM employees")
    rows = cursor.fetchall()
    conn.close()

    print("\n--- EMPLOYEE LIST ---")
    if rows:
        for row in rows:
            print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}, Dept: {row[3]}, Salary: {row[4]}")
    else:
        print("No Employees Found.")

def update_employee():
    emp_id = int(input("Enter employee ID to update: "))
    new_salary = float(input("Enter new salary: "))

    conn = get_connection()
    cursor = conn.cursor()
    query = "UPDATE employees SET salary = %s WHERE id = %s"
    cursor.execute(query, (new_salary, emp_id))
    conn.commit()
    conn.close()
    print("Employee updated successfully!")

def delete_employee():
    emp_id = int(input("Enter employee ID to delete: "))

    conn = get_connection()
    cursor = conn.cursor()
    query = "DELETE FROM employees WHERE id = %s"
    cursor.execute(query, (emp_id,))
    conn.commit()
    conn.close()
    print("Employee deleted successfully!")

def search_employee():
    keyword = input("Enter name or department to search: ")
    conn = get_connection()
    cursor = conn.cursor()
    query = "SELECT * FROM employees WHERE name LIKE %s OR department LIKE %s"
    cursor.execute(query, (f"%{keyword}%", f"%{keyword}%"))
    rows = cursor.fetchall()
    conn.close()

    print("\n--- Search Results ---")
    if rows:
        for row in rows:
            print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}, Dept: {row[3]}, Salary: {row[4]}")
    else:
        print("No matching employees found.")

def export_employee():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM employees")
    rows = cursor.fetchall()
    conn.close()

    with open(r"D:\grypon\ICEMMSC\-Aug25\day-7\employee.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Name", "Age", "Department", "Salary"])
        writer.writerows(rows)

    print("Data exported to employee.csv")

# -------------------- Main Menu --------------------
def main_menu():
    while True:
        print("\n=== Employee Management System ===")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Update Employee")
        print("4. Delete Employee")
        print("5. Search Employee")
        print("6. Export Employees to CSV")
        print("7. Exit")

        choice = input("Enter your choice: ")
        if choice == "1":
            add_employee()
        elif choice == "2":
            view_employees()
        elif choice == "3":
            update_employee()
        elif choice == "4":
            delete_employee()
        elif choice == "5":
            search_employee()
        elif choice == "6":
            export_employee()
        elif choice == "7":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main_menu()
