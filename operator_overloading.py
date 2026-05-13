'''overloading '''
class vector:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def __add__(self,other):
        return(self.a+other.a,self.b+other.b)
    def __repr__(self):
        print(self.a,self.b)
v1=vector(10,20)
v2=vector(20,40)
v3=v1+v2
print(v3)
        