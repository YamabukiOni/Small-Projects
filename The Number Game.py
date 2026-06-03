game_title = "Guess the Number"
print(game_title)

import random
secret_number = random.randint(1, 100)

attempts = 0

while True:
    guess = int(input("Guess between 1 and 100: "))
    attempts += 1

    if guess < secret_number:
        print("Too Low, higher")
    if guess > secret_number:
        print("Nu-uh, go lower")
    if guess == secret_number:
        print("not bad")
        print(secret_number)
        print(f"It took you {attempts} attempts.")
        break


