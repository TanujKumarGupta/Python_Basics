import math
root=math.sqrt(3456)
print(root)

from math import sqrt,pi   #no need of importing math
print(sqrt(5843))
print(pi)

from math import *  #this imports all func from math
print(floor(5463221.2512))

#also you can rename the imported functions
import math as m
#or 
from math import sqrt as s
print(s(625),m.floor(25.65))
print("\n All functions of math are:")
print(dir(m)) # to see all functions in math
print(m.pow,type(m.pow))


#we can also import our file import Untitled-1 and use everthing inside that
'''
import will run the commands inside the file
suppose i create a file temp.py and import in main.py so if tmep contains print("snjxsd") 
then immediatly it will be printed in main
to avoid this in temp write if __name__=="__main__" abpve the executable part
__name__ gives the name of file ,if running in temp it gives main else if running in other file it will give __temp__ 
'''