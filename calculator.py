num1=int(input("Enter number 1 : "))
oper=(input("Enter operation : "))
num2=int(input("Enter number 2 : "))


match oper:
    case '+':
        print(num1+num2)
    case '-':
        print(num1-num2)
    case '*':
        print(num1*num2)
    case '/':
        if num2!=0:print(num1/num2) 
        else:print(f'{num1}/0 is not defined in math \n {num1}/0=infinity')
    case '_':
        print('invalid input')

