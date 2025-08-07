import random

computer = random.randint(1,3)
user = int(input("Enter your choice \n1) Rock\n2) Paper\n3) Scissor\n"))

choices = {1: "Rock", 2: "Paper", 3: "Scissor"}
print(f"\nYou chose: {choices[user]}")
print(f"Computer chose: {choices[computer]}")

if computer == user:
    print("It's a draw!")
elif (computer == 1 and user == 2) or (computer == 2 and user == 3) or (computer == 3 and user == 1):
    print("You win!")
else:
    print("You lose!")