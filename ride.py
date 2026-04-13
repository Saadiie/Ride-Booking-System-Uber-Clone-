from abc import ABC, abstractmethod

class Ride(ABC):
    def __init__(self, user, driver, distance):
        self.user = user
        self.driver = driver
        self.distance = distance
        self.status = "Pending"

    @abstractmethod
    def calculate_fare(self):
        pass

    def start_ride(self):
        self.status = "Ongoing"

    def complete_ride(self):
        self.status = "Completed"
        self.driver.available = True

    def __str__(self):
        return f"{self.user.name} -> {self.driver.name} | {self.status}"


# 👇 CHILD CLASSES (Inheritance + Polymorphism)

class EconomyRide(Ride):
    def calculate_fare(self):
        return self.distance * 20


class LuxuryRide(Ride):
    def calculate_fare(self):
        return self.distance * 50