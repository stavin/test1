# Text-Based Hangman Game

A classic hangman game implemented in Python that randomly selects words from a built-in dictionary.

## Features

- Random word selection from a curated list of 70+ English words
- ASCII art hangman display showing game progress
- 6 lives (wrong guesses) before game over
- Input validation (single letters only, no repeats)
- Play again option after each game
- Clean, text-based interface

## How to Play

1. Run the game:
   ```bash
   python3 hangman.py
   ```

2. The game will display:
   - Hangman ASCII art (updates with each wrong guess)
   - The word with blanks for unguessed letters
   - Your previous guesses
   - Wrong guesses count

3. Guess one letter at a time by typing it and pressing Enter

4. Win by guessing all letters before running out of lives

5. Choose to play again or quit after each game

## Requirements

- Python 3.x

## Example Gameplay

```
==================================================
            Welcome to Hangman!
==================================================

Try to guess the word one letter at a time.
You have 6 wrong guesses before you lose.

==================================================
   ------
   |    |
   |
   |
   |
   |
-------
==================================================

Word: _ _ _ _ _ _ _

Wrong guesses (0/6): None
Guessed letters: None

Guess a letter: e
✓ Good guess! 'E' is in the word.
```

## Notes

- The game uses a built-in word list of common English words
- Words include programming terms, common nouns, and descriptive words
- All input is case-insensitive
- Press Ctrl+C to exit at any time