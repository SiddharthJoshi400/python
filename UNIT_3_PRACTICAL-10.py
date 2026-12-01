#10.Write a program to extract specific information from a text file using regular expressions.
import re

with open("original.txt", "r+") as f:
    f.write(""" this is the text file for python code where we perform task on this file
            data:
            1111111111,
            2222222222,
            3333333333,
            9999999999""")
print("Original file created.")

com = re.compile(r"f\w\w\w")
num = re.compile(r"\d\d\d\d\d\d\d\d\d\d")
with open("original.txt", "r+") as f:
    file1=str(f.read().split(" "))
    get_d = com.findall(file1)
    num_d = num.findall(file1)
    print(get_d)
    print(num_d)


