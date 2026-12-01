#4. Write a program to demonstrate instance methods class methods and static methods.
class Student:
    college = "Marwadi University"
 
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no
 
    # instance method
    def show_info(self):
        print("Name :", self.name, "| Roll No :", self.roll_no)
 
    # class method
    @classmethod
    def show_college(cls):
        print("College :", cls.college)
 
    # static method
    @staticmethod
    def greet():
        print("Welcome to MCA department")
 
s1 = Student("siddharth", 108)
s1.show_info()
Student.show_college()
Student.greet()
