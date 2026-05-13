class A:
    def __init__(self,a):
        self.a=a
class B(A):
    def __init__(self,a,b):
        super().__init__(a)
        self.b=b
class C(B):
    def __init__(self,a,b,c):
        super().__init__(a,b)
        self.c=c
    def display(self):
        print(self.a,self.b,self.c)
objC=C(23,44,34)
objC.display()