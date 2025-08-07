import random
numberRandom=random.randint(1,100)

attempt=1
while True:
    numberUser=int(input('Enter number : '))
    if numberUser==numberRandom:
        print(f'you win in {attempt}')
        break
    elif numberRandom<numberUser:
        print('Lower Number please')
        attempt+=1
    elif numberRandom>numberUser:
        print('Higher number please')
        attempt+=1