class Vehicle:
    def __init__(self, speed, mileage):
        self.speed=speed
        self.mileage = mileage
car = Vehicle(240, 18)
truck = Vehicle(100, 12)
print(car.speed)
print(car.mileage)
print(truck.speed)
print(truck.mileage)