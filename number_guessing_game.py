#______________________________________Number Guessing Game______________________________________
import random

def guess(x):
    random_number = random.randint(1,x)
    guess = 0
    attempts = 0

    while guess != random_number:
        guess = int(input(f"Guess a number between 1 and {x}: "))
        attempts += 1

        if guess < random_number:
            print("its low, guess again")
        elif guess > random_number:
            print("its high, guess again")

    print(f"You have guessed the number in {attempts} attempts. ")


guess(100)

