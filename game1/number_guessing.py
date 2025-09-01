import random

# ANSI color codes
RED = "\033[91m"      # RED: ANSI
YELLOW = "\033[93m"   # YELLOW: ANSI
GREEN = "\033[92m"    # GREEN: ANSI
RESET = "\033[0m"     # RESET: ANSI

number_to_guess = random.randint(1, 100)
while True:
    try:
        guess = int(input('Guess the number between 1 and 100: '))
        if guess < number_to_guess:
            print(f'{RED}Too low!{RESET}')
        elif guess > number_to_guess:
            print(f'{YELLOW}Too high!{RESET}')
        else:
            print(f'{GREEN}Well done!{RESET}')
            break
    except ValueError:
        print(f'{RED}Please enter a valid number{RESET}')

# How to play:
# 1. Navigate to the game1 folder in your terminal:
#    EG. cd C:\Users\Neuye\Documents\python101\game1
# 2. Run the game:
#    python number_guessing.py
# 3. Enter your guesses when prompted until you guess the