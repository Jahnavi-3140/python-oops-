class SBI():
    def __init__(self,name,bal):
        self.name=name
        self.bal=bal
    def WithDraw(self):
        amount=int(input("Enter the amount to be withdraw:"))
        if amount<=self.bal:
            self.bal-=amount
            print("Success")
        else:
            print("invalid dominations")
class Phonepe(SBI):
    def __init__(self,name,bal):
        super().__init__(name,bal)
    def WithDraw(self):
        super().WithDraw()
class Gpay(SBI):
    def __init__(self,name,bal):
        super().__init__(name,bal)
    def WithDraw(self):
        super().WithDraw()
obj=Gpay('yogi',10000)
obj1=Gpay('suman',20000)
obj2=Phonepe('ravi',30000)
obj3=Phonepe('sam',40000)
obj2.WithDraw()
