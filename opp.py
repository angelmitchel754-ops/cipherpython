class Student:
    # constructor
    def __init__(self, name, age):
        self.name = name
        self.age = age
# object
student1 = Student("Angel", 19)
print(f"{student1.name}")
print(f"{student1.age}")