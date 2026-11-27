def greet():
    print("This is my first function")
greet()    

# function with parameter
def student(name, age, course):
    print (f"Student name is {name} ")
    print (f"Student age is {age} ")
    print (f"Student course is {course} ")
student("Angel", 19, "Web Development")
student("Alex", 20, "Software Engineering")

# function with return keyword
def add_number(a,b):
    return a+b
result=add_number(6,26)
print(f"Sum: {result}")

def add_number(a,b):
    return a*b
result=add_number(3,4)
print(f"Product: {result}")