#7. Write a program to illustrate method resolution order and magic methods.
class base1:
    def display(self):
        print("inside base1 class")

class base2(base1):
    def display(self):
        print("inside base2 class")

class base3(base1):
    def display(self):
        print("inside base3 class")

class derived(base2, base3):
    pass

print("==============MRO===============")
print(derived.__mro__)
obj = derived()
obj.display()

print("==============Magic Methods===============")
class box:
    def __init__(self, items):
        self.items = items

    def __len__(self):
        return len(self.items)

    def __eq__(self, other):
        return self.items == other.items

b1 = box([10, 20, 30])
b2 = box([10, 20, 30])
print("total items in box :", len(b1))
print("both boxes equal :", b1 == b2)
