import time
def usingfor():
    for i in range(5000):
        print(i)
def usingwhile():
    i=0
    while i<5000:
        print(i)
        i=i+1

init=time.time()    #returns time in seconds float from 1st jan 1970
usingfor()
t1=time.time()-init
init=time.time()
usingwhile()
t2=time.time()-init
print(t1,t2)

time.sleep(3)
print("Wait till 3 seconds")

#strf time
t=time.localtime()
for_time=time.strftime("%Y-%M-%D %H-%M-%S",t)
for_time_2=time.strftime("%y-%m-%D %h-%m-%S",t)
#Y for 2026, y for 26, M for min, m for month(06), h for month(June), H for hours, D for date, S for sec, s adn d are for str and int
print(for_time)
print(for_time_2)