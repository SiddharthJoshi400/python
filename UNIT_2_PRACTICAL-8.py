#8. Write a program to illustrate variable scope using local global and nonlocal variables.
var1="global variable"
def show_global():
    print("this is ",var1)
def show_local():
    var2="local variabl"
    print("this is ",var2)
def show_nonlocal():
    var3="non local variable"
    def nonlocal_v():
        print("this is ",var3)
    nonlocal_v()
show_global()
show_local()
show_nonlocal()
