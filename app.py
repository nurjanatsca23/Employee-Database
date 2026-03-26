import sqlite3


# Employee Entity class
class Employee:
    def __init__(self, id=None, name="", position="", salary=0.0, hire_date=""):
        self.id = id
        self.name = name
        self.position = position
        self.salary = salary
        self.hire_date = hire_date

    def __str__(self):
        return f"Employee(id={self.id}, name='{self.name}', position='{self.position}', salary={self.salary}, hire_date='{self.hire_date}')"



# EmployeeDAO class
class EmployeeDAO:
    def __init__(self, db_name="employee_db.db"):
        self.conn = sqlite3.connect(db_name)
        self.create_table()

    def create_table(self):
        query = """
        CREATE TABLE IF NOT EXISTS employee (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            position TEXT,
            salary REAL,
            hire_date TEXT
        )
        """
        self.conn.execute(query)
        self.conn.commit()

    # create
    def insert(self, employee: Employee):
        query = "INSERT INTO employee (name, position, salary, hire_date) VALUES (?, ?, ?, ?)"
        cursor = self.conn.execute(query, (employee.name, employee.position, employee.salary, employee.hire_date))
        self.conn.commit()
        employee.id = cursor.lastrowid
        return employee.id

    # read by id
    def get_by_id(self, id: int):
        query = "SELECT * FROM employee WHERE id=?"
        cursor = self.conn.execute(query, (id,))
        row = cursor.fetchone()
        if row:
            return Employee(*row)
        return None

    # read all
    def get_all(self):
        query = "SELECT * FROM employee"
        cursor = self.conn.execute(query)
        rows = cursor.fetchall()
        return [Employee(*row) for row in rows]

    # update
    def update(self, employee: Employee):
        query = """
        UPDATE employee
        SET name=?, position=?, salary=?, hire_date=?
        WHERE id=?
        """
        self.conn.execute(query, (employee.name, employee.position, employee.salary, employee.hire_date, employee.id))
        self.conn.commit()

    # delete
    def delete(self, id: int):
        query = "DELETE FROM employee WHERE id=?"
        self.conn.execute(query, (id,))
        self.conn.commit()


# Testing (main)
def main():
    dao = EmployeeDAO()

    print("INSERT")
    emp = Employee(name="John Doe", position="Developer", salary=5000, hire_date="2024-01-01")
    emp_id = dao.insert(emp)
    print("Inserted:", emp)

    print("\nGET BY ID")
    emp_from_db = dao.get_by_id(emp_id)
    print(emp_from_db)

    print("\nGET ALL")
    all_employees = dao.get_all()
    for e in all_employees:
        print(e)

    print("\nUPDATE")
    emp_from_db.salary = 6000
    emp_from_db.position = "Senior Developer"
    dao.update(emp_from_db)
    print("Updated:", dao.get_by_id(emp_id))

    print("\nDELETE")
    dao.delete(emp_id)
    print("Deleted employee with id:", emp_id)

    print("\nGET ALL AFTER DELETE")
    for e in dao.get_all():
        print(e)


if __name__ == "__main__":
    main()