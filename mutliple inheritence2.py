class Father:
    def Functions(self):
        print("hardwork")
        print("helping")
class Mother:
    def Functions(self):
        print("cooking")
        print("scolding")
class Child():
    def Functions(self):
        print("using mobile")
        print("lazy")
        Father.Functions(self)
        Mother.Functions(self)
obj=Child()
obj.Functions()
