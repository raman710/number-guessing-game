import random

secret_number = random.randint(1, 200)

attempts = 0

while True:
    guess = int(input("Guess a number between 1 and 200: "))
    attempts += 1

    if guess > secret_number:
        print("Too High!")

    elif guess < secret_number:
        print("Too Low!")

    else:
        print("Correct!")
        print("You guessed it in", attempts, "attempts")
        break