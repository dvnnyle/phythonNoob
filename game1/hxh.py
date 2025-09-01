
import random

emoji = {'r': '👊', 'p': '🖐️', 's': '✌️'}
choices = ['r', 'p', 's']

while True:
    user_choice = input ('rock, paper, or scissors? r/p/s ').lower()
    if user_choice not in choices:
        print('invalid choice, please choose r, p, or s')
        continue
        
    computer_choice = random.choice(choices)

    print(f'You chose {emoji[user_choice]}')
    print(f'The computer chose{emoji[computer_choice]}')

    if user_choice == computer_choice:
        print("It's a tie!")
    elif (
        (user_choice == 'r' and computer_choice == 's') or 
        (user_choice == 'p' and computer_choice == 'r') or 
        (user_choice == 's' and computer_choice == 'p')):
        print("You win!")
    else: 
        print("You lose!")

    continue_choice = input('continue? (Continue? y/n)').lower()
    if continue_choice == 'n':
     break



#How to play:
#1. Navigate to the game1 folder in your terminal:
#   cd C:\Users\Neuye\Documents\python101\game1
#2. Run the game:
#   python hxh.py
#3. Enter r, p, or s when prompted to play rock, paper, scissors.
#4. Enter y to continue or n to quit after each round.

