TEMA 1 - PYTHON
Student: Marin Andrei
Echipa: E30
Coechipier: Radu Limberea

CONTINUTUL PROIECTULUI
- employee.py: fisierul original Employee furnizat de profesor
- manager.py: clasa Manager, derivata din Employee
- problema1.py: implementarea si testarea cerintelor pentru problema 1
- problema2.py: citirea datelor CSV si realizarea celor 3 grafice
- data.csv: fisierul CSV original furnizat de profesor
- Documentatie_finala_Tema1_E30.pdf: documentatia explicativa finala

CERINTE SOFTWARE
- Python 3
- pandas
- matplotlib

Instalarea bibliotecilor:
    python -m pip install pandas matplotlib

RULARE
Deschideti terminalul in folderul proiectului si executati:

Problema 1:
    python problema1.py

Problema 2:
    python problema2.py

DATELE FOLOSITE
Prenume: Andrei -> X = 6.
Nume de familie: Marin -> Y = 5.
Echipa: E30.
Membrii echipei: Marin si Limberea.
Departament: E30_Marin_Limberea.

Pentru X % 6 = 0, Manager.display_employee() afiseaza numai salariul.
Numarul de manageri este Y // 5 = 1.
Numarul de taskuri este calculat in cod prin Y // 6 = 0. Enuntul da Y/6 = 5/6 = 0,8333..., care nu este un numar intreg de taskuri. Interpretarea prin impartire intreaga este explicita in cod; rotunjirea in sus la un task trebuie confirmata cu profesorul.

OBSERVATII DESPRE FISIERUL ORIGINAL employee.py
Fisierul profesorului defineste contorul Employee.empCount, dar metoda display_emp_count() incearca sa citeasca Employee.emp_count. Din cauza diferentei de scriere, metoda poate genera AttributeError. Fisierul profesorului a fost pastrat nemodificat, iar in problema1.py contorul este afisat prin accesarea directa a atributului empCount.

Fisierul original creeaza si obiectul emp1 la import. Astfel, la executarea problemei1.py, contorul poate include si acest obiect suplimentar.

SURSE
- Enuntul temei, Tema1.v0.3.pdf.
- Documentatia oficiala Python: https://docs.python.org/3/tutorial/classes.html
- Documentatia pandas: https://pandas.pydata.org/docs/
- Documentatia Matplotlib: https://matplotlib.org/stable/users/index.html
