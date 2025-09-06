class A:
    pass
class B(A):
    pass
class C():
    pass
class D(B,C):
    pass
class E(B,C):
    pass
class F(B,D):
    pass
print(F.mro())
              
        

    
