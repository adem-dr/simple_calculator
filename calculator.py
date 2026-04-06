##functions 
history_list=[]
def show_menu():
    print("enter the operation you want to perform")
    print("1 for addition")
    print("2 for subtraction")
    print("3 for multiplication")  
    print("4 for division")
    print("5 for exit")
    print("6 for history")
    print("your choice: ",end="")
    choice=int(input())
    return choice
def get_numbers():
    print("enter the first number")
    num1=float(input())
    print("enter the second number")
    num2=float(input())
    return num1,num2
def add(num1,num2):
    return num1+num2
def subtract(num1,num2):
    return num1-num2
def multiply(num1,num2):
    return num1*num2
def divide(num1,num2):
    if num2 == 0:
        print("division by zero is not allowed")
        return None
    return num1/num2
def add_to_history(operation,num1,num2,result):
    history_list.append(f"{num1} {operation} {num2} = {result}")


def calculator(choice,num1,num2):
    match choice:
        case 1: 
            result=add(num1,num2)
            print(num1,"+",num2,"=",result)
        case 2:
            result=subtract(num1,num2)
            print(num1,"-",num2,"=",result)
        case 3:
            result=multiply(num1,num2)
            print(num1,"*",num2,"=",result)
        case 4:
            result=divide(num1,num2)
            if result is not None:
                print(num1,"/",num2,"=",result)
    return result

## main 
print("welcome to the simplest calculator ever!")
print("-----------------------------------")
while True:
    choice=show_menu()
    if choice==5:
        print("goodbye!")
        break
    elif choice in [1,2,3,4]:
        num1,num2=get_numbers()
        result=calculator(choice,num1,num2)
        if result is not None :
            operation={1:"+",2:"-",3:"*",4:"/"}[choice]
            add_to_history(operation,num1,num2,result)
    elif choice==6:
        if not history_list:
            print("no history yet")
        else:
            for item in history_list:
                print(item)
    else:
        print("invalid choice, please try again")