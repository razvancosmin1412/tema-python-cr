
from employee import Employee


class Manager(Employee):
    """Clasa Manager mosteneste clasa Employee"""

    mgr_count = 0

    def __init__(self, name, salary, task, position, department):
        super().__init__(name, salary)

        self.tasks = task
        self.position = position
        self.department = department

        Manager.mgr_count += 1

    def display_employee(self):
        # X % 6 == 1: afisam doar numele angajatului
        print("Name:", self.name)

        
if __name__ == "__main__":

    # Cream un obiect Employee
    emp1 = Employee("Ion Popescu", 4500)
    emp1.modify_task("Task 1", "Completed")

    # Cream un obiect Manager
    # Y // 5 = 1 Manager
    # Y // 6 = 1 task pentru fiecare Manager

    mgr1 = Manager(
        "Razvan-Andrei Creanga",
        7000,
        {"Task 1": "In progress"},
        "Team Lead",
        "1_Creanga"
    )

    # Afisam informatiile pentru Employee si Manager
    print("\nEmployee:")
    emp1.display_employee()

    print("\nManager:")
    mgr1.display_employee()

    # Afisam numarul de manageri creati
    print("\nNumber of managers:", Manager.mgr_count)

    # Afisam empCount printr-o instanta Employee
    print("\nEmployee count through Employee instance:")
    print(emp1.empCount)

    # Afisam empCount printr-o instanta Manager
    print("\nEmployee count through Manager instance:")
    print(mgr1.empCount)
