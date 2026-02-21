# Take user inputs
name = input("Enter name: ")
age = int(input("Enter age: "))
hair_color = input("Enter hair colour: ")
eye_color = input("Enter eye colour: ")


# --- Adult Class --- #
class Adult:
    def __init__(self, name, age, eye_color, hair_color):
        self.name = name
        self.age = age
        self.eye_color = eye_color
        self.hair_color = hair_color

    def can_drive(self):
        print(f"{self.name} is old enough to drive.")


# --- Child Subclass --- #
class Child(Adult):
    def can_drive(self):
        print(f"{self.name} is too young to drive.")


# --- Logic to determine class --- #
if age >= 18:
    person = Adult(name, age, eye_color, hair_color)
else:
    person = Child(name, age, eye_color, hair_color)

# Call the method
person.can_drive()
