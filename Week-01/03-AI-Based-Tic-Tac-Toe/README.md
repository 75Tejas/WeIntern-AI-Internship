# ♟️ AI-Based Tic-Tac-Toe

### An Intelligent Tic-Tac-Toe Game Powered by the Minimax Algorithm

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![AI](https://img.shields.io/badge/AI-Minimax-purple)
![Interface](https://img.shields.io/badge/Interface-CLI-black)
![Testing](https://img.shields.io/badge/Tests-Unittest-green)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

---

## 🎮 Overview

**AI-Based Tic-Tac-Toe** is a Python-powered game where a human player competes against an intelligent computer opponent.

This project uses the **Minimax Algorithm** to evaluate possible future moves and select the most advantageous decision.

The AI examines possible game outcomes, prioritizes winning opportunities, blocks the opponent's winning moves, and plays optimally.

The project demonstrates fundamental Artificial Intelligence concepts, including recursion, game trees, decision-making, and adversarial search.

## ✨ Features

| Feature | Description |
|---|---|
| 🧠 Intelligent AI | Uses the Minimax algorithm to choose moves. |
| 🎯 Strategic Decisions | Finds winning opportunities and blocks the opponent. |
| 👤 Human vs AI | Human competes against the computer. |
| 🎲 Interactive Gameplay | Simple command-line interface. |
| 🛡️ Input Validation | Handles invalid and occupied positions. |
| 🏆 Win Detection | Detects wins and draws. |
| 🧪 Automated Testing | Uses Python's built-in unittest framework. |
| 🔄 Optimal Play | AI uses Minimax to select optimal moves. |

## 🖥️ Game Preview

### Position Guide

```text
 1 | 2 | 3
---+---+---
 4 | 5 | 6
---+---+---
 7 | 8 | 9
```

### Example Gameplay

```text
Welcome to AI Tic-Tac-Toe!

You are X and the AI is O.

 X |   | O
---+---+---
   | X |
---+---+---
   |   | O

Enter your position (1-9):
```

- **X** — Human player
- **O** — AI opponent

## 🧠 How the AI Works

This project uses the **Minimax Algorithm**, a recursive decision-making algorithm commonly used in two-player games.

### Scoring System

| Outcome | Score |
|---|---:|
| AI wins | +10 |
| Draw | 0 |
| Human wins | -10 |

### Decision-Making Process

1. The AI examines every available position.
2. It temporarily places its symbol on the board.
3. It explores possible future moves recursively.
4. It evaluates each possible outcome.
5. It selects the move with the highest score.

### MAX and MIN Players

- **MAX:** AI player (`O`) tries to maximize the score.
- **MIN:** Human player (`X`) is assumed to minimize the AI's score.

The algorithm explores possible game states until it reaches a win, loss, or draw.

**Key AI concepts:**
- Recursion
- Game trees
- Terminal states
- Backtracking
- Optimal decision-making
- Adversarial search

## 📂 Project Structure

```text
03-AI-Based-Tic-Tac-Toe/
│
├── src/
│   ├── main.py
│   ├── game.py
│   └── minimax.py
│
├── tests/
│   ├── test_game.py
│   └── test_minimax.py
│
├── screenshots/
│
├── docs/
│
└── README.md
```

### File Description

| File | Purpose |
|---|---|
| `main.py` | Controls the game and user interaction. |
| `game.py` | Handles board creation, moves, winning conditions, and draws. |
| `minimax.py` | Implements the AI decision-making algorithm. |
| `test_game.py` | Tests game rules and board operations. |
| `test_minimax.py` | Tests AI decisions and move selection. |

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.x
- Visual Studio Code (recommended)

### Step 1: Clone the Repository

```bash
git clone https://github.com/75Tejas/WeIntern-AI-Internship.git
```

### Step 2: Navigate to the Project

```bash
cd WeIntern-AI-Internship/Week-01/03-AI-Based-Tic-Tac-Toe
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Run the Game

```bash
python src/main.py
```

## 🧪 Testing

The project uses Python's built-in `unittest` framework to verify game functionality and AI decision-making.

Run all tests from the project root:

```bash
python -m unittest discover -s tests -v
```

The test suite covers:

- Empty board creation
- Horizontal, vertical, and diagonal wins
- Draw detection
- Valid and invalid moves
- AI winning moves
- Blocking opponent moves
- Board preservation during Minimax evaluation

## 📸 Screenshots

Add actual project screenshots to the `screenshots/` folder.

Recommended screenshots:

1. Game startup and position guide.
2. Human versus AI gameplay.
3. AI blocking a winning move.
4. Game completion.
5. Successful automated test results.

## 🛠️ Technologies Used

- **Python** — Core programming language.
- **Minimax Algorithm** — AI decision-making.
- **Recursion** — Exploring future game states.
- **Unittest** — Automated testing.
- **VS Code** — Development environment.
- **Git & GitHub** — Version control and project hosting.

## 🚀 Future Improvements

- Add a graphical user interface using Tkinter or Pygame.
- Implement difficulty levels.
- Improve AI scoring to prioritize faster wins and delay unavoidable losses.
- Add a match scoreboard and game statistics.
- Add a restart and replay option.

## 🎓 Learning Outcomes

Through this project, I gained practical experience with:

- Implementing an AI algorithm.
- Understanding recursion and backtracking.
- Exploring game trees and possible future states.
- Applying decision-making strategies to a two-player game.
- Writing automated unit tests.
- Organizing a Python project into modular files.

## 👨‍💻 Author

**Tejas Vinayak Mahajan**

AI Engineering Intern — WEINTERN

[GitHub Profile](https://github.com/75Tejas)

---

<p align="center">
  <b>Built with Python 🐍 and Artificial Intelligence 🧠</b>
  <br>
  <i>Every move matters. Every decision counts.</i>
</p>
