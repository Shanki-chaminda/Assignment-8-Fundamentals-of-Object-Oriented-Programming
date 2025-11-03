class Car:
    def __init__(self, registration_number, maximum_speed):
        self.registration_number = registration_number
        self.maximum_speed = maximum_speed
        self.current_speed = 0
        self.travelled_distance = 0

# Main program
# Create a new Car object
car1 = Car("ABC-123", 142)

# Print out all the properties
print("Car Details:")
print(f"Registration Number: {car1.registration_number}")
print(f"Maximum Speed: {car1.maximum_speed} km/h")
print(f"Current Speed: {car1.current_speed} km/h")
print(f"Travelled Distance: {car1.travelled_distance} km")
