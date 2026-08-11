print("""enter the following number for operation
        1)ENTER 1 FOR ADDITION 
        2)ENTER 2 FOR SUBSTRSCTION 
        3)ENTER 3 FOR DIVISION 
        4)ENTER 4 FOR MULTIPLICTION 
""")
print()
chooice=int(input("what you want to do : "))
val1=int(input("enter first number: "))
val2=int(input("enter second number: "))

if(chooice==1):
    print("ADDITION : ",val1+val2)
elif(chooice==2):
    print("SUBSTRSCTION : ",val1-val2)
elif(chooice==3 and val2 != 0):
    print("DIVISION : ",val1/val2)
elif(chooice==4):
    print("MULTIPLICTION : ",val1*val2)
else:
    print("invalid value")

