#9. Write a program to demonstrate iterators and iterables in Python.
string="anything"
string1=iter(string)
for i in range(len(string)):
    print("string iteration : ",next(string1))
list1=[1,2,3,4,"five","six","seven"]
list_i=iter(list1)
for i in range(len(list1)):
    print("list iteration : ",next(list_i))
dictionary={"name":"siddharth joshi",
            "age":20,
            "address":"rajkot"}
dict_i=iter(dictionary)
print("dictionary",next(dict_i))
print("dictionary",next(dict_i))
print("dictionary",next(dict_i))

set1={x for x in range(1,11)}
set_i=iter(set1)
count=0
while len(set1):
    print("set:",next(set_i))
    count+=1
    if count == len(set1):
        break




