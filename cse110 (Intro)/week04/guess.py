#I added the guess counter
import random

the_n = random.randint(1, 100)

guess = 0
guess_n = 0

while guess != the_n:
    if guess > the_n:
        print("Lower... ")
    elif guess < the_n:
        print("Higher... ")
    else:
        easter = 0
    guess = int(input("Guess the magic number: "))
    guess_n = guess_n + 1

print(f"You guessed it!!! You took [{guess_n}] tries! ")