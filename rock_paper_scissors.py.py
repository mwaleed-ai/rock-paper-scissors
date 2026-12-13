rock="""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""
paper="""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""
scissors="""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""
Choices=["rock", "paper", "scissors"]
import random
print("Welcome to the Rock, Paper, Scissors Game:")
contin=input("Press Enter to continue or type (Help) for the rules: ")
if contin.lower() == "help":
    print("""             ********* RULES *********
          1) You choose and the computer choose
          2) Rock smashes Scissors -> Rock wins
          3) Scissors cut Paper -> Scissors wins
          4) Paper covers Rock -> Paper wins""")
user_choice=input("Enter your choice (rock, paper, scissors): ").lower()
if user_choice not in Choices:
    print("Invalid choice. Please run the program again and choose rock, paper, or scissors.")
else:
    if user_choice == "rock":
        print(f"\nYou chose:\n{rock}")
    elif user_choice == "paper":
        print(f"\nYou chose:\n{paper}")
    else:
        print(f"\nYou chose:\n{scissors}")
# Computer's choice
computer_choice = random.choice(Choices)
if computer_choice == "rock":
    print(f"Computer chose:\n{rock}")
elif computer_choice == "paper":
    print(f"Computer chose:\n{paper}")
else:
    print(f"Computer chose:\n{scissors}")
# Determine the winner
if user_choice == computer_choice:
    print("It's a tie!")
elif (
    (user_choice == "rock" and computer_choice == "scissors")
    or
    (user_choice == "paper" and computer_choice == "rock")
    or
    (user_choice == "scissors" and computer_choice == "paper")
):
    print(f"You win! {user_choice} beats {computer_choice}.")
else:
    print(f"You lose! {computer_choice} beats {user_choice}.")