#2. Write a program to demonstrate different import mechanisms in Python.
import module as am
from module import div
import module
a=int(input("Input first value : "))
b=int(input("Input second value : "))
print("add : ",am.sum(a,b))
print("sub : ",module.sub(a,b))
print("div : ",div(a,b))
