#inheritance of class
class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def info(self):
        print(f"{self.name} is {self.age} years old")

class Occupation(Person):
    # def __init__(self,occ):         throws error will know soon   hint: use super keyword
    #     self.occ=occ
    def showocc(self):
        print("Coder")    
p1=Person("Tanuj",21)
p1.info()
Person.info(p1)          #both 15 16 lines are same
p2=Occupation("Aryan",18)
p2.showocc()
p2.info()


'''
in class a name can anything but if it has double underscore at start then it means it has been mangled
def __init__(self):
    self.__name="Tanuj"
then obj.__name will throw error
but you can access using obj._className__name
a single underscore wont matter
'''
print("\n\n\n")
#Static methods
class Math:
    def __init__(self,num):
        self.num=num
    def addtonum(self,n):
        self.num+=n
    @staticmethod          #This is use to make a random func but associated in Math class
    def add(a,b):
        return a+b

a=Math(10)
print(a.num)
print(a.addtonum(15))          #this gives none but 15 is added
a.addtonum(15) 
print(a.num)
print(a.add(2,3))
print(Math.add(2,3))
# print(add(2,3)) will give error as add is in math class


print("\n\n\n")
class Employee:
    companyName = "Apple"
    noOfEmployees = 0

    def __init__(self, name):
        self.name = name
        self.raise_amount = 0.02
        Employee.noOfEmployees += 1

    def showDetails(self):
        print(
            f"The name of the Employee is {self.name} "
            f"and the raise amount in {self.companyName} is {self.raise_amount}"
        )


# Employee.showDetails(emp1)

emp1 = Employee("Harry")
emp1.raise_amount = 0.3
emp1.companyName = "Apple India"
emp1.showDetails()

Employee.companyName = "Google"
print(Employee.companyName)
emp2=Employee("Rohan")
emp2.companyName="Amazon"
emp2.showDetails()
print(Employee.noOfEmployees)