# #Example 1
# class Person:
#     pass  # An empty class

# print(type(Person))  # Output: <class 'type'>
# #object_name = ClassName()
# # Class (Blueprint)
# class House:
#     def __init__(self, color, rooms):
#         self.color = color
#         self.rooms = rooms

#     def describe(self):
#         return f"This house is {self.color} and has {self.rooms} rooms."

# # Objects (Houses)
# house1 = House("red",4)  # A red house with 4 rooms
# house2 = House("blue",3)  # A blue house with 3 rooms
# house3= House("black",5)

# print(house1.describe())  # Output: This house is red and has 4 rooms.
# print(house2.describe())  # Output: This house is blue and has 3 rooms.
# print(house3.describe())
# # Class (Blueprint)
# class House:
#     def __init__(self, color, rooms):
#         self.color = color
#         self.rooms = rooms

#     def describe(self):
#         return f"This house is {self.color} and has {self.rooms} rooms."

# # Objects (Houses)
# house1 = House("red", 4)  # A red house with 4 rooms
# house2 = House("blue", 3)  # A blue house with 3 rooms
# house3= House("black",5)

# print(house1.describe())  # Output: This house is red and has 4 rooms.
# print(house2.describe())  # Output: This house is blue and has 3 rooms.
# print(house3.describe())
class Person:
    species = "Homo sapiens"  # Class attribute shared by all instances

    def __init__( self, name):
        self.name = name  # Instance attribute for the person's name   self.name is attribute and name alone is value

# Creating instances of the Person class
person1 = Person("Alice")
person2 = Person("Bob")

# Printing the desired output
print(person1.name, person1.species)  # Output: Alice Homo sapiens
print(person2.name, person2.species)  # Output: 