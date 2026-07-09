# x=5

# def change():
#     x=4
#     print("x=",x)
#     y=10
#     print("y=",y)

# print(x)
# change()
# print(x)

x=5

def change():
    global x  #avoid using this as this is generally not a good practice
    x=4
    print("x=",x)
    y=10
    print("y=",y)

print(x)
change()
print(x)