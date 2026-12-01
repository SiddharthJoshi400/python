num=int(input("enter number: "))
x=str(num)
temp=0
while x:
    y=x[-1]
    z=int(y)
    temp+=z
    x=x[:-1]
    
print(temp)
