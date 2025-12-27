class Vehicles:
    def __init__(vehicleType):
        print('Vehicles is a', vehicleType )
class Car(Vehicles):
    def __init__(self):
        Vehicles.___init__('Car')
print(issubclass(Car, Vehicles))