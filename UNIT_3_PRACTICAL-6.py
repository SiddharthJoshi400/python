#6. Write a program to perform file and directory operations using os and sys modules.
import os
import sys
demo = os.path.basename("D:/154025_siddharthjoshi/unit-3")
print(demo)
demo1 = os.path.dirname("D:/154025_siddharthjoshi/unit-3")
print(demo1)
demo2 = os.path.isabs("D:/154025_siddharthjoshi/unit-3")
print(demo2)
demo3 = os.path.isdir("D:/154025_siddharthjoshi/unit-3")
print(demo3)
demo4 = os.path.isfile("D:/154025_siddharthjoshi/unit-3/PRACTICAL-6.PY")
print(demo4)

print(f"Python Version: {sys.version.split()[0]}")
print(f"Target Platform: {sys.platform}")
print(f"Script Name (sys.argv[0]): {sys.argv[0]}")
print(f"Python Path: {sys.path[0]}\n")

