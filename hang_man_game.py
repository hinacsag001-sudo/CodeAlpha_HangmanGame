import random

# 1. Five predefined words
words = ["hina", "python", "java", "pycharm", "ahad"]

# 2. Select one random word
select_word = random.choice(words)

# 3. Create hidden word dynamically
hidden_word = ["_" for letter in select_word]

# 4. Store letters already guessed
guessed_letter = []

# 5. Count incorrect guesses
incorrect_guesses = 0

print("Welcome to Hangman!")
print("The word has", len(select_word), "letters.")
print(" ".join(hidden_word))

# 6. Game loop
while incorrect_guesses < 6:

    guess = input("Enter a letter: ").lower()

    # Make sure user enters one letter
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter one letter only.")
        continue

    # 7. Check duplicate guess
    if guess in guessed_letter:
        print("You already guessed that letter.")
        continue

    # Save the new guess
    guessed_letter.append(guess)

    # 8. Check whether guess is in secret word
    if guess in select_word:

        print("Correct!")

        # Reveal every position containing the guessed letter
        for index, letter in enumerate(select_word):
            if letter == guess:
                hidden_word[index] = guess

    else:

        incorrect_guesses += 1

        print("Incorrect guess!")
        print("Incorrect guesses:", incorrect_guesses)
        print("Attempts remaining:", 6 - incorrect_guesses)

    # 9. Display current word
    print("Word:", " ".join(hidden_word))

    # 10. Check win
    if "_" not in hidden_word:
        print("Congratulations! You won!")
        print("The word was:", select_word)
        break

# 11. Check lose
if incorrect_guesses == 6 and "_" in hidden_word:
    print("Game over! You lost.")
    print("The word was:", select_word)




