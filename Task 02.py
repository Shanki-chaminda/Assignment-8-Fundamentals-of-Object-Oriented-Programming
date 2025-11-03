class Car:
    def __init__(self, registration_number, maximum_speed):
        self.registration_number = registration_number
        self.maximum_speed = maximum_speed
        self.current_speed = 0
        self.travelled_distance = 0

    # Accelerate method
    def accelerate(self, change_of_speed):
        self.current_speed += change_of_speed

        # Ensure current speed doesn't go over maximum speed
        if self.current_speed > self.maximum_speed:
            self.current_speed = self.maximum_speed

        # Ensure current speed doesn't go below 0
        elif self.current_speed < 0:
            self.current_speed = 0


# Main program
# Create a Car object
car1 = Car("ABC-123", 142)

# Accelerate in steps
car1.accelerate(30)
car1.accelerate(70)
car1.accelerate(50)

# Print current speed after accelerations
print(f"Current Speed after accelerations: {car1.current_speed} km/h")

# Emergency brake (-200 km/h)
car1.accelerate(-200)

# Print final speed
print(f"Final Speed after emergency brake: {car1.current_speed} km/h")
