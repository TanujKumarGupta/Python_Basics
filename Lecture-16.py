class Employee:
    company="Apple"
    def __init__(self,name,company):
        self.name=name
        self.company=company
    def show(self):
        print(f"The name is {self.name} and company is {self.company}")
    @classmethod   #to change the class attribute  without it instances will be change
    def change(cls,newcompany):
        cls.company=newcompany

    @classmethod
    def fromStr(cls,string):
        return cls(string.split("-")[0],string.split("-")[1])   #this will be same as Employee("Tanuj","Tesla")

e1=Employee("a","b")
e1.name="Tanuj"
e1.show()
e1.change("Tesla")
e1.show()
print(Employee.company)

e2=Employee("a","b")
s2="Ethan-Movie"
e3=Employee.fromStr(s2)
e3.show()


# Magic/Dunder 
class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def __str__(self):           #it has a return type
        return "this is str"

    def __repr__(self):
        return "This is repr"

    def __call__(self):
        print("this is call func p()")

p=Person("Tanuj",18)
print(p)
print(str(p))
print(repr(p))
p()