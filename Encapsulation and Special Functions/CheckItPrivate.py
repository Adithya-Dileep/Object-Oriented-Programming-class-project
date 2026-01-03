class Person:
    def __init__ (self, name, age):
        self.name = name
        self.__age = age
obj = Person('Adithya', 12)
print(obj.name)
print(obj.__age)