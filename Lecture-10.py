cube=lambda x:x*x*x
print(cube(4))
def double(fx,val):
    return fx(val)*2

print(double(lambda x:x*x,5))
print(double(cube,10))

add1=lambda x,y: print(x+y)
add1(5,10)

# MAP
l=[1,2,3,4,5,6]
newl=list(map(lambda x:x*x,l))
print(newl)

# FILTER
newnewl=list(filter(lambda x:x>2,l))
print(newnewl)

# REDUCE
from functools import reduce
sum1=reduce(lambda x,y:x*y,l)
print(sum1)

# is and ==
'''
is: checks whether they are at exact same memory location
==: checks the value
a=3,b=3 is and == both will give true. Same goes for tuple, strings and all immutable things
a=[1,2],b=[1,2] is will give false but == give true
'''