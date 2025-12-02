# Class: Class is a blueprint or a template.Eg. Form for an exam that contains name,age,electives,father's name etc

#Object: Specific instance created from the template(class.). Eg. Form which contains the data for Harsh 

class Employee:
    company= "HP"

    def get_salary(self): # self is important here because self is a way to reference the object of the class which is being created
        print(self)
        return 35000
    
e1 = Employee() # An object of class employee is created here
print(e1.get_salary()) # Emplotee get salary method is called
print(e1.company)
e2= Employee()
print(e2.get_salary())
print(e2.company)