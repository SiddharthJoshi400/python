#2. Write a program to demonstrate constructor and destructor usage.
class student:
    def __init__(self):
        self.name="student1"
        self.rollno="108"
        self.add="rajkot"
    def display(self):
        print(self.name,self.rollno,self.add)
    def __del__(self):
        print("all instant variable are deleted")
s1=student()
s1.display()
print(s1.name)
del s1
print(s1.name)
