class A:
    def __init__(self,a):
        self.a=a
class B(A):
    def __init__(self,a,b):
        super().__init__(a)
        self.b=b #instance variable
    def display(self):
        print(self.a,self.b)
objB=B(23,44)
objB.display()
        
    