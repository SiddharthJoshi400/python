#1. Write a program to demonstrate different types of errors and exceptions in Python.
# ZeroDivisionError
try:
    no = 108 / 0
except ZeroDivisionError as e:
    print("ZeroDivisionError :", e)
 
# ValueError
try:
    num = int("abc")
except ValueError as e:
    print("ValueError :", e)
 
# IndexError
try:
    list1 = [1, 2, 3]
    print(list1[5])
except IndexError as e:
    print("IndexError :", e)
 
# KeyError
try:
    d = {"a": 1}
    print(d["b"])
except KeyError as e:
    print("KeyError :", e)
