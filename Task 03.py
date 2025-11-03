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

    # Drive method
    def drive(self, hours):
        # Distance = speed × time
        self.travelled_distance += self.current_speed * hours


# Main program
# Create a Car object
car1 = Car("ABC-123", 142)

# Accelerate and drive
car1.accelerate(60)      # Increase speed to 60 km/h
car1.travelled_distance = 2000  # Set initial distance

# Drive for 1.5 hours
car1.drive(1.5)

# Print the updated distance
print(f"Travelled Distance: {car1.travelled_distance} km")
