# 1. Write a program to demonstrate conditional statements using if if-else and if-elif-else.
def ex_ifelse():
   
    global choose, balance
    
    print("""==================ATM==================
          1) PRESS 1 TO CHECK YOUR BALANCE
          2) PRESS 2 FOR CREDIT AMOUNT
          3) PRESS 3 FOR DEBIT AMOUNT
          4) PRESS 4 FOR EXIT""")
    
    choose = int(input("CHOOSE WHAT YOU WANT : "))
    
    if choose == 1:
        if balance == 0:
            print("YOUR BALANCE IS NULL. PLEASE CREDIT AMOUNT.")
            ex_ifelse()
        else:
            print("YOUR BALANCE : ", balance)
            ex_ifelse()
    elif choose == 2:
        add_bal = int(input("ENTER AMOUNT FOR CREDIT : "))
        balance = balance + add_bal  # Fixed the addition typo
        print("BALANCE CREDITED SUCCESSFULLY")
        ex_ifelse()
        
    elif choose == 3:
        sub_bal = int(input("ENTER AMOUNT FOR DEBIT : "))
        if sub_bal > balance:
            print("INSUFFICIENT BALANCE!")
            ex_ifelse()
        else:
            balance = balance - sub_bal
            print("BALANCE DEBITED SUCCESSFULLY")
            ex_ifelse()
            
    elif choose == 4:
        print("you are exited")
    else:
        print("Invalid value. Please choose a valid option.")
        ex_ifelse()
        
    

balance = 0
choose = 0
ex_ifelse()

