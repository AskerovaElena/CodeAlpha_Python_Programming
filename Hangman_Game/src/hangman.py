import random

def start_game():
    words = ["apple", "tiger", "house", "river", "pizza"]
    word = random.choice(words)
    guessed_letters = []
    wrong_guesses = 0
    max_wrong = 6

    print("Welcome to Hangman!")

    while wrong_guesses < max_wrong:
        display = ""
        for letter in word:
            if letter in guessed_letters:
                display += letter
            else:
                display += "_"

        print("\nWord:", display)
        print(f"Attempts used: {wrong_guesses}/{max_wrong}")

        if "_" not in display:
            print("Congratulations! You guessed the word!")
            break

        guess = input("Guess a letter: ").lower() 

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("Correct!")
        else:
            print("Wrong guess!")
            wrong_guesses += 1

    if wrong_guesses == max_wrong:
        print("\nGame Over!")
        print("The word was:", word)

if __name__ == "__main__":
    start_game()