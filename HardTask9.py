from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def make_sound(self):
        pass

class Dog(Animal):
    def make_sound(self):
        return "Гав!"

class Cat(Animal):
    def make_sound(self):
        return "Мяу!"

dog = Dog()
cat = Cat()
print(dog.make_sound())  # Гав!
print(cat.make_sound())  # Мяу!