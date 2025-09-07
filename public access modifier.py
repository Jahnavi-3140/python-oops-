class Sample():
    def __init__(self):
        self.var=40
    def Method(self):
        print(self.var)
obj=Sample()
print(obj.var)
obj.Method()




class Sample1():
    def __init__(self):
        self._var1=50
    def Method1(self):
        print(self._var1)
obj1=Sample1()
print(obj1._var1)
obj1.Method1()


 

class Sample2():
    def __init__(self):
        self.__var2=60
    def Method2(self):
        print(self.__var2)
obj2=Sample2()
obj2.Method2()
print(obj2.__var2)
