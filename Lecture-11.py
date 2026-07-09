class details:
    name="Tanuj"
    age=20
    def info(self):  #self is a keyword use to call func details
        print(f"{self.name} is {self.age} years old.")

a=details()
b=details()
b.name="Aryan"
b.age=21
a.info()
b.info()

class person():
    def __init__(self,n,o):     #constructor- it gets auto called when person()  always return None
        print("The function is called")
        self.name=n
        self.occ=o
    def info(self):
        print(f"{self.name} is {self.occ}")
a=person("Tanuj","Basketballer")
b=person("Aryan","Coder")
a.info()
b.info()