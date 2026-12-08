class Animal:
    def food(self):
        print("eats food")

class Spider(Animal):
    def web(self):
        print("Spider makes webs")

class Moth(Animal):
    def sprey(self):
        print("Moth sprays webs")

class Child(Spider, Moth):
    pass
child = Child()

child.sprey()
child.food()
