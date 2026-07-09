info={"Tanuj":"Human being","Laptop":"Object"}
print(info["Tanuj"]) #print(infor.get("tanuj")) gives none if not exist

#ordered collection
print(info)
print(info.keys())
print(info.values())

for key in info.keys:
    print(info[key])
    print(f"the key {key} gives {info[key]}")

print(info.items()) # it gives in pairs
for key,value in info.items():
    print(key,value)

#pop(what) removes popitem() removes last element
#update() , del, clear,  you can also use del(what) same as pop(what)


'''
for else loop
if there is break then loop ends which means else wont be executed
same in while else loop'''