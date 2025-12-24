class Parrot:
# Class variable
    species = 'bird'
    def __init__(self, name, age):
        self.name = name
        self.age = age
mac = Parrot("Macaw", 10)
sun = Parrot("Sun Conure", 9)
print(mac.species)
print(sun.species)
print(mac.name)
print(mac.age)
print(sun.name)
print(sun.age)