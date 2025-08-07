print('''
1)Add item
2)Remove item
3)See list
''')
filename = 'todo.txt'
option=int(input('Enter Option : '))
if option==1:
    # Open a file for appending (adds to existing content)
    task=input('Enter Task : \n')
    with open('todo.txt', 'a') as file:
        file.write(f"{task}\n")
elif option==2:
    itemRemove=int(input('Enter item number you want to delete : '))
    
    
    with open(filename, 'r') as file:
        lines = file.readlines()
  
    
        del lines[(itemRemove)]

    with open(filename, 'w') as file:
        file.writelines(lines)

elif option==3:
     with open(filename, 'r') as file:
        contents = file.read()
        print(contents)