class A():
    a=10
    b=20
class B(A):
    c=30
    b=40
obj=B()
print(obj.c)
print(obj.a)
