import random   # This helps the computer make random choices

# Pictures for Rock, Paper, and Scissors
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

# Put all pictures in a list so we can use them easily
game_images = [rock, paper, scissors]

# Ask the player to choose Rock, Paper, or Scissors
print("Welcome to Rock, Paper, Scissors!")
print("Type 0 for Rock ✊, 1 for Paper ✋, or 2 for Scissors ✌️")

user_choice = int(input("Your choice: "))

# Check if the player entered a valid number
if user_choice < 0 or user_choice > 2:
    print("Oops! That’s not a valid choice 😅")
else:
    # Show the player's choice
    print("You chose:")
    print(game_images[user_choice])

    # Computer makes a random choice
    computer_choice = random.randint(0, 2)
    print("Computer chose:")
    print(game_images[computer_choice])

    # Decide who wins
    if user_choice == computer_choice:
        print("It's a draw 🤝")
    elif user_choice == 0 and computer_choice == 2:
        print("You win 🎉 Rock crushes Scissors!")
    elif user_choice == 2 and computer_choice == 0:
        print("You lose 😢 Rock crushes Scissors!")
    elif user_choice > computer_choice:
        print("You win 🎉")
    else:
        print("You lose 😢")