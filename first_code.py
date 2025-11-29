def add(x,y):
    return x+y
def sub(x,y):
    return x-y
def mul(x,y):
    return x*y
def div(x,y):
    if y == 0:
        return "0 can not be a divisor"
    else:
        return x/y
def show_menue():
    print("-"*40, "\n"," "*18, "Calculator","\n", "-"*40, "\n1 to add", "\n2 to subtract", "\n3 to multiply", "\n4 to divide")

show_menue()

while True:
    entry= input("please choose a menue item within 1 to 5: ")
    if entry not in ["1", "2", "3", "4", "5"]:
        print("invalid input")
        continue
    if entry == "5":
        print("Thank you for using the app")
        break
    try:
        num1=float(input("Insert 1st number: "))
        num2=float(input("Insert 2nd number: "))
    except ValueError:
        print("only number is allowed")
        continue
    if entry== "1":
        print(f"Addition of {num1} and {num2} = {add(num1,num2)}")
    elif entry == "2":
        print(f"Subtraction of {num1} and {num2} = {sub(num1, num2)}")
    elif entry == "3":
        print(f"Multiplication of {num1} and {num2} = {mul(num1, num2)}")
    elif entry == "4":
        print(f"Division of {num1} and {num2} = {div(num1, num2)}")
    else:
        print("check again")
            

    


class Calculator:
    def add(self, x, y):
        return x+y
    def sub(self, x, y):
        return x-y
    def mul(self, x, y):
        return x*y
    def div(self, x, y):
        if y==0:
            return "0 can not be a divisor"
        else:
            return x/y
    
    def show_menue(self):
        print("-"*40, "\n", " "*18, "menu","\n","-"*40,"\n1 to add","\n2 to subtract","\n3 to multiply", "\n4 to divide")
    
accounts = Calculator()
accounts.show_menue()

while True:
    entry= input("please enter desired calculation no from 1 to 5 ")

    if entry not in ["1", "2", "3", "4", "5"]:
        print("invalid input")
        continue
    elif entry == "5":
        print("thank you for using the app")
        break
    try:
        val1= float(input("Enter 1st number: "))
        val2= float(input("Enter 2nd number: "))
    except ValError:
        Print("ONly number is allowed")
        continue

    if entry=="1":
        print(f"{val1}+{val2}= {accounts.add(val1,val2)}")
    elif entry =="2":
        print(f"{val1}-{val2}= {accounts.sub(val1,val2)}")
    elif entry=="3":
            print(f"{val1}*{val2}= {accounts.mul(val1,val2)}")
    elif entry== "4":
        print(f"{val1}/{val2}= {accounts.div(val1,val2)}")
    else:
        print("outside of context")

    