class Parent:
    a=10
    b=20
class Parent1:
    c=30
    d=40
class Child(Parent,Parent1):
    e=50
    f=60
obj=Child()
print(obj.a)
print(obj.b)
print(obj.c)
print(obj.d)
print(obj.e)
print(obj.f)
