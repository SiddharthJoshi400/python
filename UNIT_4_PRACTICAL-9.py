#9. Write a program to read and write data into a file using different file modes.
# write mode ('w')
with open("demo_file.txt", "w") as f:
    f.write("Hello, this is line 1.\n")
 
# append mode ('a')
with open("demo_file.txt", "a") as f:
    f.write("This is appended line 2.\n")
 
# read mode ('r')
with open("demo_file.txt", "r") as f:
    print("File Content (r mode):")
    print(f.read())
 
# read and write mode ('r+')
with open("demo_file.txt", "r+") as f:
    print("First line (r+ mode):", f.readline())
