# Welcome message
#Computer chooses a random number
#Start the loop
#   User enters a number
#   If the number is smaller - say "My number is bigger"
#   If the number is larger - say "My number is smaller"
#   If the numberis equal - say "Congratulations! You guessed it!" and end the loop


print("Welcome to the 'Guess the Number' game!")

import random 
secret_number = random.randint(1, 100)
print(" I have chosen a number between 1 and 100. Can you guess it?")
while True:
    guess = int(input("Enter your guess:"))
    
    if guess < secret_number:
        print("My number is bigger!")
    elif guess > secret_number:
        print("My number is smaller!")
    else:
        print("Congratulations! You guessed it!")
        break