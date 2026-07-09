f=open('myfile.txt','r') #def as 'r'
print(f)
text=f.read()    # you cant read if you channge above com as 'w'
print(text)
f.close()
'''write
n=open('myfile2.txt','w')
print(f)
n.write("hello tanuj kumar gupta")
n.close()'''

#rt to read text file which is by def rb to open file in binary like jpg,pdf,exe,etc
n=open('myfile2.txt','a')
n.write("\nhello")
n.close()

with open("myfile2.txt",'a') as f:   #this closes file after loop
    f.write("\ninside with")

f=open("myfile.txt")
