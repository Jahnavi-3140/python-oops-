class Sample():
    def Add(Self,*args):
        count=0
        for ele in args:
            count+=ele
        print(count)
obj=Sample()
obj.Add(3,4,1,7)
obj.Add(1,2,3)
obj.Add(4)
obj.Add(6,7)



class Sample1():
    def Add1(self,a=0,b=0,c=0,d=0):
        print(a+b+c+d)
obj1=Sample1()
obj1.Add1(3,4,1,8)
obj1.Add1(1,2,3)
obj1.Add1(4)
obj1.Add1(6,7,8)
obj1.Add1(1,2,3,4)



from functools import reduce
class Sample2():
    def Add2(Self,*args):
        print(reduce(lambda a,b:a+b ,args))
obj2=Sample2()
obj2.Add2(3,4,1,7)
obj2.Add2(1,2,3,4)
obj2.Add2(4)
obj2.Add2(6,7)
