
import random

# ANSI color codes for dice numbers
COLORS = [
    "\033[91m",  # 1 - Red
    "\033[93m",  # 2 - Yellow
    "\033[92m",  # 3 - Green
    "\033[94m",  # 4 - Blue
    "\033[95m",  # 5 - Magenta
    "\033[96m"   # 6 - Cyan
]
RESET = "\033[0m"

while True:
    choice = input('roll the dice? (Y or N):')
    choice_lower = choice.strip().lower()
    if choice_lower == 'y':
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        color1 = COLORS[die1 - 1]
        color2 = COLORS[die2 - 1]
        print(f'you rolled ({color1}{die1}{RESET} and {color2}{die2}{RESET})')
    elif choice_lower == 'n':
        print('thank you, goodbye')
        break
    else:
        print('invalid input, please enter Y or N (case insensitive)')

# How to play:
# 1. Navigate to the game1 folder in your terminal:
#    cd C:\Users\Neuye\Documents\python101\game1
# 2. Run the game:
#    python dice_rolling_game.py
