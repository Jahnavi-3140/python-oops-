class Sample():
    a=10
    def Method1(self):
        print("hello")
class Sample2(Sample):
    b=20
    def Method2(self):
        print("hi")
obj=Sample2()
print(obj.a)
print(obj.b)
obj.Method1()
obj.Method2()
