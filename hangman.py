import random

words = ["apple", "tiger", "chair", "robot", "plant"]
word = random.choice(words)

guessed_letters = []
attempts = 6

print("Welcome to Hangman Game!")

while attempts > 0:
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter
        else:
            display += "_"

    print("\nWord:", display)

    if display == word:
        print("🎉 You guessed the word correctly!")
        break

    # AUTO GUESS (instead of input)
    guess = random.choice('abcdefghijklmnopqrstuvwxyz')
    guess = input("Enter a letter: ").lower()
    print("You entered:", guess)
    if guess in guessed_letters:
        print("Already guessed!")
    elif guess in word:
        print("Correct guess!")
        guessed_letters.append(guess)
    else:
        print("Wrong guess!")
        attempts -= 1
        guessed_letters.append(guess)

    print("Attempts left:", attempts)

if attempts == 0:
    print("❌ Game Over! The word was:", word)
