#7. Write a program to demonstrate list dictionary and set comprehensions
num=int(input("enter value : "))
list1=[num * i for i in range(1,11)]
print("list : ",list1)
dict1={f"{num}X{i}":num*i for i in range(1,11)}
print("dictionary : ",dict1)
set1={i for i in list1}
print("set :",set1)
