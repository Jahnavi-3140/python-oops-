class Sample():
    def Messages(self):
        print("Good afternoon")
class Sample1(Sample):
    def Messages1(self):
        print("good morning")
        Sample.Messages(self)
obj=Sample1()
obj.Messages1()
