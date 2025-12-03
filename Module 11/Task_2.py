class Car:
    def __init__(self, reg_number, max_speed):
        self.reg_number = reg_number
        self.max_speed = max_speed
        self.km_counter = 0

    def drive(self, hours, speed):
        distance = hours * speed
        self.km_counter += distance

class ElectricCar(Car):
    def __init__(self, reg_number, max_speed, battery_capacity):
        super().__init__(reg_number, max_speed)
        self.battery_capacity = battery_capacity

class GasolineCar(Car):
    def __init__(self, reg_number, max_speed, tank_volume):
        super().__init__(reg_number, max_speed)
        self.tank_volume = tank_volume

electric = ElectricCar("ABC-15", 180, 52.5)
gasoline = GasolineCar("ACD-123", 165, 32.3)

electric_speed = 120
gasoline_speed = 140

electric.drive(3, electric_speed)
gasoline.drive(3, gasoline_speed)

print("Electric car km:", electric.km_counter)
print("Gasoline car km:", gasoline.km_counter)
