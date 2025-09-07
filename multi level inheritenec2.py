class Sample():
    def __init__(self,chats,dp):
        self.chats=chats
        self.dp=dp
    def display(self):
        print(self.chats)
        print(self.dp)
class Sample1(Sample):
    def __init__(self,chats,dp,audio_call,status):
        self.audio_call=audio_call
        self.status=status
        Sample__init__(self,chats,dp)
    def display(self):
        Sample.display(self)
        print(self.audio_call)
        print(self.status)
class Sample2(Sample1):
    def __init__(self,chats,dp,audio_call,status,vd,mentions):
        self.vd=vd
        self.mentions=mentions
        Sample1__init__(self,chats,dp,audio_call,status)
    def display(self):
        Sample1.display()
        print(self.vd)
        print(self.mentions)
obj=Sample2('possible','no profile','not avaliable','no status','not reachablr','no mention')
obj.display()
