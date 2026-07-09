#walrus operator
foods=list()
while True:
    food=input("What food? ")
    if food=='quit':
        break
    foods.append(food)
print(foods)

#using :
newfoods=list()
while (food:=input("What food? ")) !="quit":
    newfoods.append(food)
print(newfoods)