#!/usr/bin/env python3
"""
Text-based Hangman Game
Randomly selects words from a dictionary and lets you guess them letter by letter.
"""

import random
import sys

# Dictionary of words - using a curated list of common English words
WORD_LIST = [
    "python", "javascript", "computer", "programming", "algorithm",
    "function", "variable", "database", "network", "security",
    "developer", "software", "hardware", "internet", "keyboard",
    "monitor", "application", "framework", "library", "repository",
    "terminal", "command", "execute", "compile", "debugging",
    "interface", "abstract", "encapsulation", "inheritance", "polymorphism",
    "adventure", "beautiful", "challenge", "difference", "education",
    "favorite", "generous", "happiness", "important", "javascript",
    "knowledge", "language", "mountain", "necessary", "opportunity",
    "perspective", "question", "remember", "strategy", "technology",
    "umbrella", "vacation", "wonderful", "yesterday", "anonymous",
    "brilliant", "chocolate", "dangerous", "elephant", "fantastic",
    "guitar", "hospital", "incredible", "joyful", "kangaroo",
    "lightning", "magnificent", "notebook", "orchestra", "paragraph",
    "quicksilver", "restaurant", "saxophone", "telephone", "universal",
    "volunteer", "watermelon", "xylophone", "yellowstone", "zoology"
]

# Hangman ASCII art stages
HANGMAN_STAGES = [
    """
       ------
       |    |
       |
       |
       |
       |
    -------
    """,
    """
       ------
       |    |
       |    O
       |
       |
       |
    -------
    """,
    """
       ------
       |    |
       |    O
       |    |
       |
       |
    -------
    """,
    """
       ------
       |    |
       |    O
       |   /|
       |
       |
    -------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |
       |
    -------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   /
       |
    -------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   / \\
       |
    -------
    """
]

def get_random_word():
    """Select a random word from the dictionary."""
    return random.choice(WORD_LIST).upper()

def display_game_state(word, guessed_letters, wrong_guesses):
    """Display the current state of the game."""
    print("\n" + "="*50)
    print(HANGMAN_STAGES[len(wrong_guesses)])
    print("="*50)

    # Display the word with guessed letters
    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print(f"\nWord: {display_word}")
    print(f"\nWrong guesses ({len(wrong_guesses)}/6): {', '.join(sorted(wrong_guesses)) if wrong_guesses else 'None'}")
    print(f"Guessed letters: {', '.join(sorted(guessed_letters)) if guessed_letters else 'None'}")

def get_player_guess(guessed_letters):
    """Get a valid guess from the player."""
    while True:
        guess = input("\nGuess a letter: ").upper().strip()

        if len(guess) != 1:
            print("Please enter a single letter.")
            continue

        if not guess.isalpha():
            print("Please enter a valid letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter. Try again.")
            continue

        return guess

def play_hangman():
    """Main game loop."""
    print("="*50)
    print("Welcome to Hangman!".center(50))
    print("="*50)
    print("\nTry to guess the word one letter at a time.")
    print("You have 6 wrong guesses before you lose.")

    word = get_random_word()
    guessed_letters = set()
    wrong_guesses = set()
    max_wrong = 6

    while len(wrong_guesses) < max_wrong:
        display_game_state(word, guessed_letters, wrong_guesses)

        # Check if player has won
        if all(letter in guessed_letters for letter in word):
            print("\n" + "="*50)
            print("🎉 Congratulations! You won!".center(50))
            print(f"The word was: {word}".center(50))
            print("="*50)
            return True

        # Get player's guess
        guess = get_player_guess(guessed_letters)
        guessed_letters.add(guess)

        if guess in word:
            print(f"✓ Good guess! '{guess}' is in the word.")
        else:
            wrong_guesses.add(guess)
            print(f"✗ Sorry! '{guess}' is not in the word.")

    # Player lost
    display_game_state(word, guessed_letters, wrong_guesses)
    print("\n" + "="*50)
    print("💀 Game Over! You lost!".center(50))
    print(f"The word was: {word}".center(50))
    print("="*50)
    return False

def main():
    """Main entry point."""
    while True:
        play_hangman()

        play_again = input("\nWould you like to play again? (y/n): ").lower().strip()
        if play_again != 'y' and play_again != 'yes':
            print("\nThanks for playing! Goodbye!")
            break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nGame interrupted. Goodbye!")
        sys.exit(0)
