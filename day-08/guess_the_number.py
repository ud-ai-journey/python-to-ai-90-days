# Guess the number: your first game, built with everything from Python days 1 to 8
import random

secret = random.randint(1, 100)      # the library, from day 7


def hint(guess):                     # a function, from day 6
    if guess < secret:               # if, elif, else
        return "go higher"
    elif guess > secret:
        return "go lower"
    else:
        return "you got it!"


guesses = []                         # an empty list, from day 5
guess = 0

while guess != secret:               # keep asking until it is right
    try:
        guess = int(input("Guess: "))
    except ValueError:               # someone typed a word
        print("Numbers only")
        continue
    guesses.append(guess)
    print(hint(guess))

score = len(guesses)
print("You took", score, "guesses")

with open("score.txt", "w") as file:  # save your score in a file
    file.write(str(score))
