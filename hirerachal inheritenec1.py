class parent():
    a=10
    b=20
class Child(parent):
    c=30
    d=40
class Child1(parent):
    e=50
    f=60
obj=Child1()

print(obj.a)
print(obj.b)
print(obj.e)
print(obj.f)
print(obj.c)
print(obj.d)
