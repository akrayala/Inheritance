class vechile:
    def __init__(self,color,name):
        self.color = color
        self.name = name
    def display(self):
       print(f"Your vechile color is {self.color}")
       print(f"Your Vechile Name is {self.name}")
class bus(vechile):
    def __init__(self, color, name,TireColor):
        vechile.__init__(self,color,name)
        self.TireColor =TireColor
    def display(self):
        print(f"My TireColor is {self.TireColor}")
Object1 = bus("black", "SchoolBus","grey")
Object1.display()
        