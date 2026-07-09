x=[1,2,3]
print(dir(x))  #gives list of func which can be used
print(x.__add__)
# print(x.__addd__)  will give error as it is not in the dir of dict

class person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
        self.hobby="Basketball"
    
p=person("Tanuj",21)
print(p.__dict__)    #  ---> {'name': 'Tanuj', 'age': 21}

print(help(str))
print("\n\n\n")
print(help(person))