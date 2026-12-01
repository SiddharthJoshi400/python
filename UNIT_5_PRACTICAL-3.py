#3. Write a program to define and raise user-defined exceptions.
class InvalidAgeError(Exception):
    pass
 
try:
    age = int(input("Enter your age : "))
    if age < 18:
        raise InvalidAgeError("Age must be 18 or above")
    else:
        print("You are eligible")
except InvalidAgeError as e:
    print("Custom Exception :", e)
