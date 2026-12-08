from employee import Employee
from manager import Manager
import math
# Datele studentului: Marin Andrei
X = 6  # numarul literelor din prenumele Andrei
Y = 5  # numarul literelor din numele de familie Marin

# Echipa E30: numele de familie ale celor doi membri, separate prin "_".
department = "E30_Marin_Limberea"

manager_count = Y // 5
tasks_per_manager = math.ceil(Y / 6)
# Angajat obisnuit. Constructorul Employee original primeste doar name si salary.
employee = Employee("Andrei", 5000)
employee.modify_task("Verificare documentatie", "New")
employee.modify_task("Testare", "In progress")

# Manager primeste task ca dictionar task_name:status.
manager_tasks = {
    f"Task {i + 1}": "New"
    for i in range(tasks_per_manager)
}

managers = []
for i in range(manager_count):
    manager = Manager(
        name="Andrei Marin",
        salary=6500,
        task=manager_tasks.copy(),
        position="Developer",
        department=department
    )
    managers.append(manager)

print("Afisare angajat Employee:")
employee.display_employee()

print("\nAfisare obiecte Manager:")
for manager in managers:
    manager.display_employee()

# In fisierul profesorului atributul se numeste empCount, cu C mare,
# nu emp_count. Afisam atributul clasei pentru ambele tipuri de instante.
print("\nContoare:")
print("Employee.empCount prin instanta Employee:", employee.empCount)
print("Employee.empCount prin instanta Manager:", managers[0].empCount if managers else Employee.empCount)
print("Manager.mgr_count:", Manager.mgr_count)

print("\nDepartament:", managers[0].department if managers else department)
print("Numar de taskuri pentru fiecare Manager:", tasks_per_manager)



