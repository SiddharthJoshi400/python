#8. Write a program to explain mutable and immutable objects in Python
#mutable:
#list:
print("these are mutable sequence:")
list1=[1,2,3,5,6]
print("list:",list1)
list1[3]=4
list1[4]=5
print("changed list:",list1)

# set:
print("\nset (mutable):")
set1 = {1, 2, 3}
print("set:", set1)
set1.add(4)
print("changed set:", set1)

# dictionary:
print("\ndictionary (mutable):")
dict1 = {"name": "Rahul", "age": 20}
print("dictionary:", dict1)
dict1["age"] = 21
print("changed dictionary:", dict1)

#immutable:
print("\nthese are immutable objects:")
tuple1 = (1, 2, 3, 4)
print("tuple:", tuple1)
print("Tuple's value can't be change.")



