# Activity 2: Polymorphism Challenge

class Animal:
    def move(self):
        pass


class Dog(Animal):
    def move(self):
        return "Running 🐕"


class Bird(Animal):
    def move(self):
        return "Flying 🐦"


class Fish(Animal):
    def move(self):
        return "Swimming 🐟"


# Example usage
animals = [Dog(), Bird(), Fish()]

for animal in animals:
    print(animal.move())
