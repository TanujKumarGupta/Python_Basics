import multiprocessing
import requests

def download(url,name):
    print(f"Started downloading File {name}")
    response=requests.get(url)
    open(f"files/file{name}.jpg","wb").write(response.content)
    print(f"Done downloading File {name}")

url="http://picsum.photos/2000/3000"

'''
for i in range(5):
    download(url,i)
This download one after another, tus a slow process
'''
#to download parralelly
if __name__=="__main__":
    pros=[]
    for i in range(10):
        p=multiprocessing.Process(target=download,args=[url,i])
        p.start()
        pros.append(p)

    for p in pros:
        p.join()

#can also use pool ececutor
from concurrent.futures import ProcessPoolExecutor
with ProcessPoolExecutor() as executor:
    l1 = [url for i in range(60)]
    l2 = [i for i in range(60)]

    results = executor.map(download, l1, l2)

    for r in results:
        print(r)