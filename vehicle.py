class Vehicle:
    def __init__(self, model, number):
        self.model = model
        self.number = number

    def __str__(self):
        return f"{self.model} ({self.number})"