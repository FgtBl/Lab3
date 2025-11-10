import json

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def to_json(self):
        return json.dumps(self.__dict__)

person = Person("Alice", 30)
print(person.to_json())