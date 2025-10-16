class bird:
    def __init__(self):
        print("bird is ready")
    def whoisthis(self):
        print("bird")
    def swim(self):
        print("Swim faster")
class penguin(bird):
    def __init__(self):
       bird.__init__(self)
    def display(self):
          print("Swim Faster")
Object1= penguin()
Object1.display()
Object1.whoisthis()
Object1.swim()
class sparrow(bird):
    def __init__(self):
        bird.__init__(self)
    def display(self):
        print("Fly Faster")
Object2 = sparrow()
Object2.display()
Object2.swim()
Object2.whoisthis()