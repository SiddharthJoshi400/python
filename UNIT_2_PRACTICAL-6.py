#6. Write a program to iterate over lists strings and dictionaries using loops. 
list1=[1,2,"three","four"]
string="string"
dict1={"A":"one",
       "B":"two",
       "c":"three",
       "D":"four"}

for l in list1:
    print("list : ",l)
for s in string:
    print("string: ",s)
for k,v in dict1.items():
    print(f"key:{k} value : {v}")
