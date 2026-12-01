#5. Write a program to implement single multilevel and multiple inheritance.
print("==============Single Inheritance===============")
class Parent:
    def show_parent(self):
        print("This is Parent class")
 
class Child(Parent):
    def show_child(self):
        print("This is Child class")
 
c = Child()
c.show_parent()
c.show_child()
 
print("==============Multilevel Inheritance===============")
class GrandParent:
    def gp(self):
        print("This is GrandParent class")
 
class Father(GrandParent):
    def f(self):
        print("This is Father class")
 
class Son(Father):
    def s(self):
        print("This is Son class")
 
son1 = Son()
son1.gp()
son1.f()
son1.s()
 
print("==============Multiple Inheritance===============")
class A:
    def display_a(self):
        print("This is class A")
 
class B:
    def display_b(self):
        print("This is class B")
 
class C(A, B):
    def display_c(self):
        print("This is class C")
 
obj = C()
obj.display_a()
obj.display_b()
obj.display_c()
