a=input()
try:
    for i in range(1,11):
        print(f"{int(a)} X {i} = {int(a)*i}")
except:
    print("Invalid Input")

print("rest of the code")
# also you can write except Execption as e: then the error will be saved as e ,so you can use that error
try:
    num=int(input("Enter an number: "))
    a=[1,2,3]
    print(a[num])
except ValueError:
    print("Invalid integer")
except IndexError:
    print("Index error")


#finally: is a keyword which is always executed, in an fucntion even you return early
b=int(input("Enter a double digit value: "))
if not 9<b<100:
    raise ValueError("Double digit value only")
print("its ok rest of code can be executed")
