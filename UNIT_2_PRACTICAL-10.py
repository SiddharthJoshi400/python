#10.Write a program to generate a sequence of numbers using generator functions and yield keyword.
def generat(a):
    for n in range(a):
        #if n % 2 == 0:
            yield n
temp=generat(11)
print(next(temp))
print(next(temp))
print(next(temp))


