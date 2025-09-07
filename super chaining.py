class version1():
    def Messages(self):
        print("good Morning")
    def Status(self):
        print("hello")
    def reel_zoom(self):
        print("possible")
class version2(version1):
    def Messages(self):
        print("good afternoon")
        super().Messages()
    def Channel(self):
        print("new feature")
        super().reel_zoom()
obj=version2()
obj.Messages()
obj.Channel()
