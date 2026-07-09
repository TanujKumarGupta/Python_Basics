# letter="My name is {} and i am from {}"
# print(letter.format("tanuj","india"))
# print(letter)


letter="My name is {1} and i am from {0}"
name="tanuj"
country="india"
print(letter.format(country,name))

print(f"My name is {name} and i am from {country}")  #fstring
print(f" How to show fstring: My name is {{name}} and i am from {{country}}") 
txt="for only {price:.2f} do not buy"
print(txt.format(price=49.216155415))
price=49.216155415
print(f"for only {price:.2f} do not buy")

#to make strrinf
print(f"{2*30}")