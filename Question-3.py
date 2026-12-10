class Details:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def getName(self):
        return self.name

    def getAge(self):
        return self.age

class Employee(Details):
    def __init__(self, name, age, employee_id, department):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.department = department

    def getEmployeeDetails(self):
        print("Employee Details")
        print("Name:", self.getName())
        print("Age:", self.getAge())
        print("Employee ID:", self.employee_id)
        print("Department:", self.department)

class Patient(Details):
    def __init__(self, name, age, patient_id, disease):
        super().__init__(name, age)
        self.patient_id = patient_id
        self.disease = disease

    def getPatientDetails(self):
        print("Patient Details")
        print("Name:", self.getName())
        print("Age:", self.getAge())
        print("Patient ID:", self.patient_id)
        print("Disease:", self.disease)

print("Enter the employee details")
n1 = input("Name: ")
a1 = int(input("Age: "))
e_id = input("Employee ID: ")
dept = input("Department: ")

print("Enter the patient details")
n2 = input("Name: ")
a2 = int(input("Age: "))
p_id = input("Patient ID: ")
dis = input("Disease: ")

print()
e = Employee(n1, a1, e_id, dept)
e.getEmployeeDetails()
print()
p = Patient(n2, a2, p_id, dis)
p.getPatientDetails()
