import random

choices = ("r", "p", "s")
emojis = {'r': '🪨', 'p': '📃', 's': '✂️'}

while True:
    user_choice = input("Rock, Paper, Scissors? (r/p/s)").lower()

    if user_choice not in choices:
        print("Invalid choice! Please choose 'r', 'p', or 's'.")
        continue

    computer_choice = random.choice(choices)
    print(f'you choose {emojis[user_choice]}')
    print(f'computer choose {emojis[computer_choice]}')

    if user_choice == computer_choice:
        print("It's a tie!")
    elif ((user_choice == 'r' and computer_choice == 's') or
        (user_choice == 'p' and computer_choice == 'r') or
        (user_choice == 's' and computer_choice == 'p')):
        print("You win!")
    else:
        print("You lose!")

    should_continue = input("Do you want to play again? (y/n): ").lower()
    if should_continue == 'n':
        break