# a python program that checks if a person is eligible to vote or no

age=int(input("Enter your age: "))
if age >= 18:
    print("You are eligible to vote")
else:
    print("You cant vote... underage")

# a program that checks if a number is odd or even

num1=int(input("Enter a number: "))
if num1 % 2 == 0:
    print("The number is even")
else:
    print("The number is odd")        

# a program that checks between 3 numbers which is the biggest

num1=int(input("Enter first number: "))    
num2=int(input("Enter second number: "))    
num3=int(input("Enter third number: "))

if num1 >= num2 and num1 >= num3:
    print(f"The biggest number is {num1}")
elif num2 >= num1 and num2 >= num3:
    print(f"The biggest number is {num2}")
else:
    print(f"The biggest number is {num3}")        