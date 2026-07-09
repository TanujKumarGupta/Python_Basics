f=open("myfile2.txt")
i=0
while True:
    i=i+1
    line=f.readline()
    if not line:
        break
    m1=line.split(",")[0]
    m2=line.split(",")[1]
    m3=line.split(",")[2]
    print(f"Marks of student {i} in English is: {m1}")
    print(f"Marks of student {i} in Maths is: {m2}")
    print(f"Marks of student {i} in SST is: {m3}")

    print(line)
f.close()
f=open('myfile.txt','w')            #this clears the existing file and make new file
lines=['line1\n','line2\n','line3\n']
f.writelines(lines)
f.close()
#or you can write in loop for line in lines: 

with open('myfile3.txt') as m:
    m.seek(6)     #skip 6 letters aka bytes
    data=m.read(5)
    print(m.tell())     # return the position of where we are in file
    print(data)

with open('myfile3.txt','a') as m:
    m.truncate(9)    #makes the file size 9 and if already then makes null

with open('myfile3.txt','r') as m:
    print(m.read())