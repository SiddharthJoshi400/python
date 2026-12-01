#2. Write a program to check whether a number is positive negative or zero using nested conditions.
num=int(input("Enter a value:"))
if num >= 0:
    if num == 0:
        print(f"{num} is zero")
    else:
        print(f"{num} is positive")
else:
    print(f"{num} is negative")
    
