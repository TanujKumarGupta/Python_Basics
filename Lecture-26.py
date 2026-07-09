x=69
match x:
    case 0:
        print("zero")
    case 1:
        print("one")
    case _ if x!=69:
        print("no 69")
    case _ :
        print("other")

for k in range(9):
    print(k,end=", ")
print("\n")
a=50
for j in range(1,20,5):  #wont work as a!=60 means true which is 1
    print(j,end=", ")
    a+=1
print(a)
a=6
while(a==5):
    print("yes")
else:
    print("no")

print("\n")
x=True
y=10
while(x==True or y<5):  # do while loop
    print(y," ")
    y+=1
    x=False

def sums(a=10,b=50):            #if value of a,b are not given then it will assume the def value
    print(a+b)
    pass # to leave function empty


print("yes")
sums(5,7)
sum(b=9) 
sum(b=8,a=5)