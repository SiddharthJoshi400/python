#8. Write a program to demonstrate encapsulation and abstraction using classes.
from abc import ABC, abstractmethod
 
print("==============Encapsulation===============")
class Account:
    def __init__(self, balance):
        self.__balance = balance   # private variable
    def get_balance(self):
        return self.__balance
    def deposit(self, amount):
        self.__balance += amount
 
acc = Account(1000)
acc.deposit(500)
print("Current Balance :", acc.get_balance())
 
print("==============Abstraction===============")
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
 
class Square(Shape):
    def __init__(self, side):
        self.side = side
    def area(self):
        return self.side * self.side
 
sq = Square(5)
print("Area of Square :", sq.area())
