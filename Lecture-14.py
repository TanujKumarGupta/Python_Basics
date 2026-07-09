#Getters And Setters
class MyClass:
    def __init__(self,value):
        self.value=value

    def info(self):
        print(f"Value is {self.value}")
    
    @property       #it is used to make getters  ** it should always return a val and not print 
    def ten_val(self):
        return 10*self.value

    @ten_val.setter           #it is used to make setters
    def ten_val(self,value):
        self.value=value/2

obj=MyClass(10)
obj.info()
print(obj.ten_val)
obj.info()
obj.ten_val=50  #not obj.ten_val(50)
obj.info()
obj.value=10
obj.info()