class Vehicle:
    def __init__(self, max_speed, milage):
        self.max_speed = max_speed
        self.milage = milage

modelX = Vehicle(240, 18)
print("Model X has a max speed of", modelX.max_speed, "kmph and a milage of", modelX.milage, "kmpl")

ModelY = Vehicle(200, 20)
print("Model Y has a max speed of", ModelY.max_speed, "kmph and a milage of", ModelY.milage, "kmpl")