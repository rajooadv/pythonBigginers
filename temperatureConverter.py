option=int(input('1)C to F\n2)F to C\n  '))
value=float(input('Enter Temperature : '))
if option==1:
    print((value*9/5) + 32)
elif option==2:
    print((value-32)*5/9)
else:
    print('invalid input')