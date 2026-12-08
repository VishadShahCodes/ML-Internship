class Dog:
    def __init__(self, name: str):
        self.name = name

    def speak(self):
        return f"{self.name} says Woof"

class Cat:
    def __init__(self, name: str):
        self.name = name

    def speak(self):
        return f"{self.name} says Meow"

class Cow:
    def __init__(self, name: str):
        self.name = name

    def speak(self):
        return f"{self.name} says Moo"

animals = [Dog(name='Tommy'), Cat(name='Kitty'), Cow(name='Gauri')]

for animal in animals:
    print(animal.speak())

print(len('hello'))
print(len([1, 2, 3]))
print(2 + 3)
print('2' + '3')