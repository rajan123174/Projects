# Day one of project 
# Thoughts behind the logics to build rolling game :->
#Loop until user wants to quit
# Ask : User roll the dice?
#if user enters y 
#    Generate Two random numbers 
#    Print them
# If user enters n
#.   Print a thank you message 
#.   Terminate
# Else 
#.  print Invalid choice

import random

while True:
    choice = input("Roll the dice? (y/n): ").lower()
    if choice == 'y':
        die1 = random.randint(1,6)
        die2 = random.randint(1,6)
        print(f'({die1},{die2})')
    elif choice == 'n':
        print("Thank you for playing!")
        break
    else:
        print("Invalid choice. Please enter 'y' or 'n'.")



