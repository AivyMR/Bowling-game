# 🎳 Bowling Game Score Calculator

A Python console application that simulates a bowling scorecard for up to four players. The program allows players to enter rolls frame by frame while automatically calculating cumulative scores.

## Features

- Supports **1 to 4 players**
- Interactive console interface
- Automatic bowling score calculation
- Real-time score table after every frame
- Supports:
  - ✅ Strikes (`X`)
  - ✅ Spares (`/`)
  - ✅ Misses (`-`)
  - ✅ Numeric rolls (`0-9`)
- Includes predefined test cases for validation
- Modular architecture separating scoring logic from the user interface

---

## Project Structure

```
.
├── bowling_game.py          # Core scoring logic
├── bowling_game_menu.py     # Console interface and gameplay
├── README.md
└── Manuals
    ├── User Manual.pdf
    └── Technical Manual.pdf
```

---

## Requirements

- Python **3.8** or later

No external libraries are required.

---

## Running the Application

Clone the repository:

```bash
git clone https://github.com/your-username/bowling-game.git
cd bowling-game
```

Run the program:

```bash
python bowling_game_menu.py
```

---

## Input Format

| Input | Meaning |
|-------|---------|
| `X` | Strike |
| `/` | Spare |
| `-` | Miss (0 pins) |
| `0-9` | Number of pins knocked down |

### Examples

| Input | Description |
|--------|-------------|
| `X` | Strike |
| `7,/` | Seven followed by a spare |
| `1,4` | Knock down one pin, then four pins |

---

## Game Modes

### Interactive Mode

Players enter each frame manually while the application calculates and displays cumulative scores.

### Test Mode

Runs predefined bowling games to verify scoring correctness.

---

## Score Display

After every frame the program prints:

- Rolls entered for each frame
- Running cumulative score
- Final score after Frame 10

---

## Architecture

The application is divided into two modules.

### `bowling_game.py`

Responsible for the bowling scoring logic.

Main functions:

- `safe_read()`
- `list_to_sequence()`
- `parse_rolls()`
- `score_player()`
- `score_game()`
- `format_frame_rolls()`
- `score_player_partial()`

---

### `bowling_game_menu.py`

Responsible for user interaction.

Main functions:

- `make_row()`
- `print_score_table()`
- `print_score_table_test()`
- `parse_frame_input()`
- `validate_frame_input()`
- `ask_int()`
- `test_score_game()`
- `main()`

---

## Error Handling

The application validates user input and raises appropriate errors when:

- Invalid roll symbols are entered.
- Frame structure is incorrect.
- The 10th frame contains an invalid number of rolls.
- More than four players are entered.

---

## Technologies Used

- Python 3

---

## Authors

Aivy Masis

---

Developed as a Bowling Game Score Calculator project using Python.
