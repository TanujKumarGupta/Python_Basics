#Greet

def greet(fx):
    def mfx():
        print("Good Morning")
        fx()
        print("Thanks For using this Function")
    return mfx

@greet
def hello():
    print("Hello World")
# @greet        this will show error as mfx dont have args
def add1(a,b):
    print(a+b)
    return a+b
def subtract(a,b):
    print("This is sub func",a-b)

add1(5,10)
hello()
#or you can use greet(hello)() instead of @greet

def newgreet(fx):
    def mfx(*args,**kwargs):  #* is for tuple, and ** is for dict
        print("Hi,this is Tanuj")
        fx(*args,**kwargs)
        print("Byee")
    return mfx

@newgreet
def add2(a,b,c):
    print(a+b+c)
    return a+b+c
add2(10,20,30)  
# greet(add2)(10,20,30)  if not @greet