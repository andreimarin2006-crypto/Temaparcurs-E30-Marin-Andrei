from employee import Employee


class Manager(Employee):
    """Manager este o subclasa a clasei Employee."""

    mgr_count = 0

    def __init__(self, name, salary, task, position, department):
        # Constructorul original Employee primeste doar name si salary.
        super().__init__(name, salary)

        # Employee creeaza deja self.tasks = {}.
        # Argumentul task primit de Manager reprezinta dictionarul taskurilor.
        self.tasks = task
        self.position = position
        self.department = department

        Manager.mgr_count += 1

    def display_employee(self):
        # Andrei: X = 6, deci X % 6 == 0.
        # Cerinta solicita afisarea exclusiv a salariului.
        print("Salariu: ", self.salary)
