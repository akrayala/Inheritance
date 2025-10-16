class dad:
    def __init__(self,Hight,eyes):
        self.Hight = Hight
        self.eyes = eyes
    def display(self):
        print(f"Your Eye Color is{self.eyes}")
        print(f"Your Hight is {self.Hight}")
class child(dad):
    def __init__(self, Hight, eyes,age,name):
        dad.__init__(self,Hight,eyes)
        self.age= age
        self.name = name
object1 = child(167,"Blue",14,"Max")
object1.display()

