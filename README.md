# 🎯 Sam's Hangman

A fun, terminal-based Hangman game written in Python. Guess the hidden word letter by letter — but watch out, you only have 6 lives!

---

## 📖 About the Project

Sam's Hangman is a mini Python project that runs entirely in the terminal (miniterm). A random secret word is chosen from a word list and the player must guess it one letter at a time. The game tracks correct and incorrect guesses, provides live feedback, and lets you play as many rounds as you like.

---

## 🎮 How to Play

1. Run the script — you'll be given the **length** of the secret word as a hint.
2. Enter one letter at a time when prompted.
3. After each guess you'll see:
   - The current state of the word (revealed letters + underscores for unknowns)
   - How many **lives** you have remaining (starting at 6)
   - Lists of letters you've guessed correctly and incorrectly
4. **Win** by guessing all letters before running out of lives.
5. When the round ends, choose to play again or quit.

---

## 🚀 Getting Started

### Prerequisites

- Python 3.x installed on your machine
- A plain-text word list file (one word per line, or space-separated)

### Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/samanthapscott/sams-hangman.git
   cd sams-hangman
   ```

2. **Add your word list**  
   By default the script looks for a file at:
   ```
   /Users/samanthascott/Downloads/words (1).txt
   ```
   Update the `words_file` path in `Hangman Miniterm Project.py` to point to your own word list:
   ```python
   words_file = r"path/to/your/words.txt"
   ```

3. **Run the game**
   ```bash
   python "Hangman Miniterm Project.py"
   ```

---

## 🗂️ Project Structure

```
sams-hangman/
├── Hangman Miniterm Project.py   # Main game script
└── README.md                     # Project documentation
```

---

## ✨ Features

- 🔀 **Random word selection** from a customisable word list
- 💡 **Word-length hint** at the start of every round
- ✅ **Correct / incorrect guess tracking** displayed each turn
- ❤️ **6 lives** per round with a live countdown
- 🔁 **Play-again loop** — keep going without restarting the script
- 🛡️ **Input validation** — rejects non-letter and multi-character inputs

---

## 🛠️ Built With

- **Python 3** — standard library only (`random`, built-in file I/O)

---

## 👩‍💻 Author

**Samantha Scott**  
GitHub: [@samanthapscott](https://github.com/samanthapscott)
