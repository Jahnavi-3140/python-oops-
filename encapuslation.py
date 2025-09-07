class Sample():
    def __init__(self):
        self.__var=40
    def getter(self):
        return self.__var
    def setter(self):
        self.__var=50
obj=Sample()
print(obj.getter())
obj.setter()
print(obj.getter())
