#3. Write a program to generate a multiplication table using a for loop. 
num=int(input("enter a number : "))
for i in range(1,11):
    print(f"{num} X {i} = {i*num}")
