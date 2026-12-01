#10. Write a program to perform file pointer operations using seek and tell methods.
with open("pointer_demo.txt", "w") as f:
    f.write("Python Programming Language")
 
with open("pointer_demo.txt", "r") as f:
    print("Initial pointer position :", f.tell())
    print("Read 6 chars :", f.read(6))
    print("Current pointer position :", f.tell())
    f.seek(0)
    print("Pointer after seek(0) :", f.tell())
    print("Read full text :", f.read())
