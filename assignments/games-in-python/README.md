# 📘 Assignment: Games in Python

## 🎯 Objective

Practice string manipulation, loops, conditionals, random selection, and user input by building a complete Hangman word-guessing game.

## 📝 Tasks

### 🛠️ Set Up the Game

#### Description
Create the initial data and state needed to run a game of Hangman.

#### Requirements
Completed program should:

- Store at least five words in a predefined list
- Randomly select a word from the list
- Give the player a limited number of incorrect guesses
- Display the hidden word using underscores for unrevealed letters

### 🛠️ Implement Letter Guessing

#### Description
Add a loop that repeatedly asks the player to guess letters and updates the game after each guess.

#### Requirements
Completed program should:

- Accept a single letter from the user as each guess
- Reveal every matching letter in the hidden word
- Track guesses that are not in the word
- Reduce the remaining incorrect guesses after an incorrect guess
- Do not count repeated guesses as additional incorrect guesses

### 🛠️ Finish the Game

#### Description
Add win and lose conditions and display the final result clearly.

#### Requirements
Completed program should:

- End the game when the player reveals the entire word
- End the game when the player runs out of incorrect guesses
- Display a success message when the player wins
- Display the hidden word and a message explaining the loss when the player loses
- Allow the player to see which letters they have already guessed
