class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def drive(self):
        print (f'{self.brand}, {self.model}is drive')

my_car = Car('Toyota','Vios')
my_car.drive()

class ElectricCar(Car):
    def __init__(self, battery_size):
        self.battery_size = battery_size
    
    def charge(self):
        print (f'Battery is charging...{self.battery_size}')

my_car = ElectricCar('45%')
my_car.charge()