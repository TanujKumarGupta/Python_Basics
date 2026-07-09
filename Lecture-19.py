#operators overloading
class vector:
    def __init__(self,i,j,k):
        self.i=i
        self.j=j
        self.k=k
    def __add__(self,x):
        return vector(self.i+x.i,self.j+x.j,self.k+x.k)
    def __call__(self):
        print(f"{self.i}i+{self.j}j+{self.k}k")
v1=vector(1,5,6)
v2=vector(5,9,7)
print(v3:=(v1+v2))
v3()