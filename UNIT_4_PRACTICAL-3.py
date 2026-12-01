#3. Write a program to illustrate instance variables and class variables.

class class_a:
    class1="this is a class1 (class variable)"
    class2="this is a class2 (class variable)"
    def __init__(self,instance1,instance2):
        self.instance1=instance1
        self.instance2=instance2

var=class_a("this is a instance1","this is a instance2")
print(var.class1)
print(var.class2)
print(var.instance1)
print(var.instance2)

        
