# Tower of Hanoi Simulator — Stack-Based Micro-Project

A menu-driven Python console application that simulates the **Tower of Hanoi** puzzle using a **custom fixed-capacity stack** written from scratch. All three pegs (and the undo history) are stacks, and every move is shown on an ASCII board.

**Data structure:** Stack | **Difficulty:** Medium | **Language:** Python 3 (no external libraries)

## Features

- **Custom `CustomStack` class**: a fixed-size list (`[None] * capacity`) plus an integer `top` pointer starting at `-1`. It provides `push`, `pop`, `peek`, `is_empty` and `is_full`, and it never uses `list.append()` or `list.pop()`.
- **Four stacks**: Peg A (Source), Peg B (Auxiliary), Peg C (Destination), and an Undo History stack.
- **Six menu options**: new game (1–8 disks), manual move, undo, display and peek, recursive auto-solve shown move by move, and exit.
- **Robust validation**: the program handles non-numeric or out-of-range input, stack underflow, stack overflow, a larger disk placed on a smaller one, a same-peg move, and an undo with empty history. It never crashes, and Ctrl+C or EOF also exits cleanly.
- A win message reports your move count against the optimal `2^n − 1`.

## Setup & Run

```bash
git clone https://github.com/<your-username>/tower-of-hanoi-simulator.git
cd tower-of-hanoi-simulator
python3 tower_of_hanoi.py        # Python 3.6+ required
```

## Sample board (3 disks, after moving disk 1 to C)

```
   |         |         |
  ===        |         |
 =====       |         =
-------   -------   -------
   A         B         C
```

## Menu

| Option | Action | Stack operations used |
|---|---|---|
| 1 | New Game / Reset Disks (1–8) | `clear`, `push` |
| 2 | Move Disk | `is_empty`, `is_full`, `peek`, `pop`, `push` (+ history `push`) |
| 3 | Undo Last Move | history `pop`, peg `pop`/`push` |
| 4 | Display All Stacks & Peek | `peek`, traversal |
| 5 | Recursive Auto-Solve | `pop`/`push` for each of the `2^n − 1` moves |
| 6 | Exit | — |

## Complexity Analysis

| Operation | Time | Space |
|---|---|---|
| `push` / `pop` / `peek` / `is_empty` / `is_full` | O(1) | O(1) |
| Manual move (validate + pop + push + record) | O(1) | O(1) |
| Undo | O(1) | O(1) |
| Display board | O(n) | O(n) |
| New game / reset | O(n) | O(n) + O(2^n) history capacity |
| Recursive auto-solve | O(2^n) moves (O(n·2^n) including printing every board) | O(n) recursion depth |

- **Auto-solve recurrence:** T(n) = 2T(n−1) + 1, which gives T(n) = 2^n − 1 moves.
- **Storage:** the three pegs use O(n) space, sized to n each. The history stack is pre-allocated at 2·(2^n − 1) slots, which is 510 for n = 8.

## Test Cases

| # | Test case | Input sequence | Expected output |
|---|-----------|----------------|-----------------|
| 1 | Non-numeric menu choice | `x` | `Invalid input 'x': please enter a whole number.` Menu shown again |
| 2 | Out-of-range menu choice | `9` | `Out of range: enter a number from 1 to 6.` |
| 3 | Out-of-range disk count | `1` → `9` | `Out of range: enter a number from 1 to 8.` Game unchanged |
| 4 | New game, n = 1 | `1` → `1` | `New game started with 1 disk(s).` Peg A = [1] |
| 5 | Undo with empty history | `3` (fresh game) | `Nothing to undo: Undo History stack is empty.` |
| 6 | Pop from empty peg (underflow) | `2` → `B` → `C` | `Stack Underflow: Peg B is empty, nothing to move.` |
| 7 | Move to the same peg | `2` → `A` → `A` | `Invalid move: source and destination are the same peg.` |
| 8 | Invalid peg letter | `2` → `Z` | `Invalid peg 'Z': choose A, B or C.` |
| 9 | Valid move + win (n = 1) | `2` → `A` → `C` | `Moved disk 1 from Peg A to Peg C.` then `Congratulations! Solved in 1 moves (optimal is 1).` |
| 10 | Full stack (history overflow) | n = 1, moves A→B, B→C, then C→A (history capacity = 2) | `Stack Overflow: Undo History is full. Undo some moves or start a new game.` |
| 11 | Larger on smaller (rule violation) | n = 3, A→B, then A→B | `Rule violation: cannot place disk 2 on smaller disk 1.` |
| 12 | Undo a valid move | n = 3, A→C, then `3` | `Undid move: disk 1 returned from Peg C to Peg A.` |
| 13 | Display & peek | n = 3, A→C, then `4` | Peg A [3, 2] peek 2; Peg B [] EMPTY; Peg C [1] peek 1; history peek A->C |
| 14 | Auto-solve, n = 3 | `1` → `3`, `5` | 7 steps: A→C, A→B, C→B, A→C, B→A, B→C, A→C; each board printed; `Solved in 7 moves.` |
| 15 | Exit | `6` | `Exiting Tower of Hanoi Simulator. Goodbye!` Program ends |

## Project Structure

```
tower-of-hanoi-simulator/
├── tower_of_hanoi.py              # complete source code
├── README.md                      # this file
├── LICENSE                        # MIT licence
├── .gitignore
└── docs/
    └── Tower_of_Hanoi_Report.pdf  # project report
```

## Report

The full project report is in [`docs/Tower_of_Hanoi_Report.pdf`](docs/Tower_of_Hanoi_Report.pdf).

## Author

Shaik Mohammad Junaid — AIML-A
