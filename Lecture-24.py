import threading
import time

def func(seconds):
    print(f"Sleeping for {seconds} seconds")
    time.sleep(seconds)

def main():
    time1=time.perf_counter()
    t1=threading.Thread(target=func,args=[4])
    t2=threading.Thread(target=func,args=[3])
    t3=threading.Thread(target=func,args=[2])
    
    #starting all the functions and leaving to get it done
    t1.start()
    t2.start()
    t3.start()
    #if we get time now then it will not wait the func to finish and return 0. some seconds
    #to wait for func to finish
    t1.join()
    t2.join()
    t3.join()
    time2=time.perf_counter()
    print(time2-time1) 

main()
from concurrent.futures import ThreadPoolExecutor

#same work as main but better fucntionality
def pool():
    with ThreadPoolExecutor() as executor:
        #future1=executor.submit(func,3)     this is syntax for single entities
        #for list or iterables
        l=[3,4,5]
        results=executor.map(func,l)
        for result in results:
            print(result)

pool()