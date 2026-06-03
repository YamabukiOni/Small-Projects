#Title
game_title = "The Better Wordle"
print(game_title)
print("bet you suck")
max_turns = 5
turns_taken = 0
print ("you have " + str(max_turns - turns_taken) + " turns left")



word_bank = ["about", "above", "abuse", "actor", "acute", "admit", "adopt",
    "adult", "after", "again", "agent", "agree", "ahead", "alarm",
    "album", "alert", "alike", "alive", "allow", "alone", "along",
    "alter", "among", "anger", "angle", "angry", "apart", "apple",
    "apply", "arena", "argue", "arise", "array", "aside", "asset",
    "audio", "audit", "avoid", "award", "aware", "badly", "baker",
    "bases", "basic", "beach", "began", "begin", "being", "below", 
    'apple', 'watch', 'house', 'table', 'cause',  'breed', 'bread',
    'clean', 'break', 'black', 'clock', 'drive', 'joust', 'value', 'zebra',
    'quick', "grape", "house", "chair", "table",
    "bread", "plant", "stone", "light", "water",
    "cloud", "beach", "smile", "train", "world",
    "heart", "music", "dance", "tiger", "zebra",
    "eagle", "river", "ocean", "flame", "storm"]

import random
random.choice(word_bank)

incorrect_guesses = []
misplaced_guesses = []
correct_guesses = []
max_turns = 5
turns_taken = 0

word_to_guess = random.choice(word_bank)
print("you have " + str(max_turns - turns_taken) + " turns left")

while turns_taken < max_turns:
    while True:
        guess = input("Guess the damn word: ").lower()
        if len(guess) == 5 and guess.isalpha():
            break
        print("Please enter a 5-letter word.")

    if guess == word_to_guess:
        print("Impressive")
        break

    for index, c in enumerate(guess):
        if c == word_to_guess[index]:
            print(c, end=" ")
            if c in misplaced_guesses:
                misplaced_guesses.remove(c)
            if c not in correct_guesses:
                correct_guesses.append(c)
        elif c in word_to_guess:
            if c not in misplaced_guesses:
                misplaced_guesses.append(c)
            print("_", end=" ")
        else:
            if c not in incorrect_guesses:
                incorrect_guesses.append(c)
            print("_", end=" ")

    print("\n")
    print("Misplaced letters:", misplaced_guesses)
    print("Incorrect letters:", incorrect_guesses)
    turns_taken += 1
    print("you have " + str(max_turns - turns_taken) + " turns left")

if turns_taken >= max_turns and guess != word_to_guess:
    print("failure")
