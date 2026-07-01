# Memory_Puzzle_Game

A GUI-based **Memory Puzzle Game** developed in **Python** using the **Tkinter** library. The objective of the game is to match all pairs of hidden cards before the countdown timer reaches zero. This project was completed as part of my **Python Programming Internship at Rhombix Technologies**.

## 📌 Project Overview

The Memory Puzzle Game is designed to improve memory and concentration by challenging players to remember the positions of hidden cards. The player reveals two cards at a time, and if both cards match, they remain visible. Otherwise, they are flipped back over. The game ends when all pairs are matched or the timer expires.

## 🎯 Features

* Interactive Graphical User Interface (GUI)
* 4 × 4 card grid containing 8 matching pairs
* Random card arrangement every time the game starts
* 60-second countdown timer
* Score tracking system
* Automatic match detection
* Win and Game Over messages
* Protection against multiple clicks while cards are being checked
* Simple and beginner-friendly Python code with comments

## 🛠 Technologies Used

* Python 3.x
* Tkinter (GUI Library)
* Random Module

No external libraries are required because **Tkinter** comes pre-installed with Python.

# 🎮 Game Rules

1. Click any card to reveal its symbol.
2. Click another card to reveal a second symbol.
3. If both symbols match:

   * They remain visible.
   * Your score increases by **10 points**.
4. If they don't match:

   * They are hidden again after a short delay.
5. Match all pairs before the timer reaches **0** to win the game.

# 📖 Code Explanation

## Import Statements

```python
import tkinter as tk
from tkinter import messagebox
import random
```

### Purpose

* **tkinter** creates the graphical user interface.
* **messagebox** displays win and game-over messages.
* **random** shuffles the cards before each game.

## Game Variables

```python
symbols
buttons
revealed
matched
score
time_left
locked
```

### Explanation

### symbols

Stores all card symbols.

```python
symbols = list("AABBCCDDEEFFGGHH")
```

Each letter appears twice to create matching pairs.

### buttons

Stores references to every card button.

```python
buttons = []
```

This allows the program to update button text and state.

### revealed

Keeps track of the currently opened cards.

Example:

```
revealed = [3, 8]
```

Meaning the player has opened card 3 and card 8.

### matched

Stores indexes of cards that have already been matched.

Matched cards cannot be selected again.

### score

Stores the player's current score.

Each successful match adds **10 points**.

### time_left

Stores the remaining game time.

Starts at

```
60 seconds
```

and decreases every second.

### locked

```python
locked = False
```

This variable prevents users from clicking additional cards while the program is checking whether two revealed cards match.

Without this variable, users could click multiple cards quickly and cause errors.

# Functions Explanation

## update_timer()

### Purpose

Runs the countdown timer.

### How it Works

* Decreases the timer every second.
* Updates the timer label.
* Ends the game when the timer reaches zero.

## reveal_card(index)

### Purpose

Handles the player's card click.

### Steps

1. Checks whether clicking is currently allowed.
2. Prevents selecting already matched cards.
3. Reveals the selected symbol.
4. Stores the card index inside `revealed`.
5. When two cards are selected, waits briefly before checking for a match.

## check_match()

### Purpose

Determines whether the two selected cards match.

### If cards match

* Adds them to the matched list.
* Disables the matched buttons.
* Increases the score.
* Checks whether all pairs are matched.

### If cards do not match

* Hides both cards again.
* Clears the revealed list.
* Allows the player to continue.

# Game Flow

```
Start Game
      │
Shuffle Cards
      │
Display Board
      │
Player Selects Card
      │
Player Selects Second Card
      │
Check Match
 ┌───────────────┐
 │               │
Match         No Match
 │               │
Increase      Hide Cards
Score
 │
All Cards Matched?
 │
Yes
 │
Display Winner
```
# Learning Outcomes

This project helped me practice:

* Python Programming
* Tkinter GUI Development
* Event-Driven Programming
* Game Logic Design
* Randomization
* Functions
* Lists
* Conditional Statements
* Timers
* Debugging
* State Management

# Future Improvements

Some features that can be added in future versions include:

* Difficulty Levels (Easy, Medium, Hard)
* Restart Game Button
* Best Score System
* Background Music
* Sound Effects
* Card Flip Animation
* Different Card Themes
* Player Name Input
* Dark Mode
* Move Counter

# Author

**Muhammad Usman**

