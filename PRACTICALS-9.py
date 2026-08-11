#9.Write a program to define and use user-defined functions with different types of arguments
#Positional/Required Arguments:
print("\nPositional/Required Arguments:")
def add(a, b):
    return a + b
print("Sum of 5 and 3:",add(5,3))

#Default Arguments
print("\nDefault Arguments:")
def greet(name, message="Hello"):
    print(message, name)
greet("siddharth")
greet("mitesh", "Good Morning\n")

#Keyword Arguments
print("\nKeyword Arguments:")
def student(name, age):
    print("Name:", name, "| Age:", age)

student(age=20, name="siddharth")

# 4. Variable-length Arguments (*args)
print("\nVariable-length Arguments (*args):")
def total_sum(*numbers):
    print("parameters : ", numbers)
    print("Sum of parameters: ", sum(numbers))
total_sum(1, 2, 3, 4, 5)

