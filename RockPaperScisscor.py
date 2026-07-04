import random

items = ["rock", "paper", "scissors"]

user = input("Enter rock, paper or scissors: ").lower()

computer = random.choice(items)

print("Computer chose:", computer)

if user == computer:
    print("It's a tie!")

elif user == "rock" and computer == "scissors":
    print("You win!")

elif user == "paper" and computer == "rock":
    print("You win!")

elif user == "scissors" and computer == "paper":
    print("You win!")

elif user in items:
    print("Computer wins!")

else:
    print("Invalid input.")