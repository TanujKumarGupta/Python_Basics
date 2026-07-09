tup=(1,)   #if (1) then class will be int
# tuple cant be changed
print(type(tup),tup)
ntup=(1,2,3,4)
if 4 in ntup:
    print("yes")

#to make any changes we must convert in list  like 
temp=list(ntup)
temp.append(5)
temp.pop(2) #pop(index)
ntup=tuple(temp)
print(ntup)
'''
can use count(), index(what to find, startindex,endindex)
'''