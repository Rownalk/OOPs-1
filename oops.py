# Define a class for the Robot
class Robot:
    def __init__(self, name, model, purpose):
        self.name = name
        self.model = model
        self.purpose = purpose

    def introduce(self):
        print(f"🤖 Hello! I am {self.name}.")
        print(f"🛠 Model: {self.model}")
        print(f"🎯 My purpose is: {self.purpose}")

# Create an object of the Robot class
my_robot = Robot("RoboShin", "XJ-2025", "Helping humans with daily works.")

# Call the method to introduce the robot
my_robot.introduce()