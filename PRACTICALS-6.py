#6. Write a program to illustrate the use of tuples and sets with basic operations.

tuple1=(11,12,13,14)
print(tuple1)
tuple2=("a","b","c","d")
tuple3=()
print(tuple3)
print ("tuple1[0]: ", tuple1[0])
print ("tuple2[1:5]: ", tuple2[1:5])
tuple3 = tuple1 + tuple2
print ("Concatenation:",tuple3)
del tuple3
#print(tuple3)
print("length: ",len(tuple1))
print("Repetition : ",tuple2 * 4)
print("membership",11 in tuple1)

for x in (1,2,3) :
    print (f"Iteration : {x} ",end = '')

