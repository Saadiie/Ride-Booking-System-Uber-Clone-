from vehicle import Vehicle

class Driver:
    def __init__(self, name, vehicle):
        self.name = name
        self.vehicle = vehicle
        self.available = True

    def __str__(self):
        return f"Driver: {self.name}, Vehicle: {self.vehicle}"