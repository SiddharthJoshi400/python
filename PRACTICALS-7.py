#7. Write a program to create a dictionary and demonstrate dictionary methods and iteration
dictionary={
    "Name":"siddharth_joshi",
    "Roll_no":10,
    "course":"M.C.A"
    }
print("==============simple dictionary===============")
print("dictionary[Name] :",dictionary["Name"])
print("dictionary[Roll_no] :",dictionary["Roll_no"])
print("dictionary[course] :",dictionary["course"],end="")

print("==============dictionary manipulate============")
dictionary["university"]="marwadi"
print("dict[university]: ",dictionary["university"])
dictionary["Roll_no"]="108"
print(" updated dictionary[Roll_no] :",dictionary["Roll_no"])
del dictionary["university"]
print("dictionary:",dictionary)
dictionary.clear()
print("cleared dictionary:",dictionary)
print("length",len(dictionary))
print("type : ",type(dictionary))
dictionary2=dictionary.copy()
print("copied dictionary : ",dictionary2)
print("==============iteration============")
dictionary3={
    "Name":"siddharth_joshi",
    "Roll_no":10,
    "course":"M.C.A"
    }
for d,v in dictionary3.items():
    print("key:",d)
    print("value:",v)


for d in dictionary3.keys():
    print("key:",d)
   
for v in dictionary3.values():
    print("values:",v)











