#1. Write a program to create and import a user-defined module.
def sum(a,b):
    return a + b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    try:
        return a/b
    except ZeroDivisonError:
        print("Error: You cannot divide by zero!")
    
        

