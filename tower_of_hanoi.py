"""
tower_of_hanoi.py
=================
Tower of Hanoi Simulator - Three stacks, shown move by move.
Data Structure : Stack (custom, fixed-capacity, array-based)
Difficulty     : Medium

The program is menu-driven. Every peg is a CustomStack, and a fourth
CustomStack records move history so moves can be undone. Python's built-in
list.append() / list.pop() are NOT used for any stack operation.
"""

MIN_DISKS = 1
MAX_DISKS = 8
PEG_NAMES = ("A", "B", "C")          # A = Source, B = Auxiliary, C = Destination
PEG_LABELS = {"A": "Source", "B": "Auxiliary", "C": "Destination"}


# ---------------------------------------------------------------------------
# Custom stack coded from scratch
# ---------------------------------------------------------------------------
class CustomStack:
    """Fixed-capacity stack backed by a pre-allocated list and a 'top' index."""

    def __init__(self, capacity, name="Stack"):
        if capacity < 1:
            raise ValueError("Capacity must be at least 1")
        self.capacity = capacity
        self.items = [None] * capacity   # fixed-size storage, never resized
        self.top = -1                    # -1 means the stack is empty
        self.name = name

    def is_empty(self):
        """True when no element is stored."""
        return self.top == -1

    def is_full(self):
        """True when every slot is used."""
        return self.top == self.capacity - 1

    def push(self, value):
        """Place value on top. Raises OverflowError if the stack is full."""
        if self.is_full():
            raise OverflowError(f"Stack Overflow: '{self.name}' is full "
                                f"(capacity {self.capacity}).")
        self.top += 1
        self.items[self.top] = value

    def pop(self):
        """Remove and return the top value. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError(f"Stack Underflow: '{self.name}' is empty.")
        value = self.items[self.top]
        self.items[self.top] = None      # clear the slot
        self.top -= 1
        return value

    def peek(self):
        """Return the top value without removing it (None if empty)."""
        if self.is_empty():
            return None
        return self.items[self.top]

    def size(self):
        return self.top + 1

    def clear(self):
        """Empty the stack in place."""
        for i in range(self.top + 1):
            self.items[i] = None
        self.top = -1

    def to_list(self):
        """Bottom-to-top snapshot (for display only)."""
        return [self.items[i] for i in range(self.top + 1)]


# ---------------------------------------------------------------------------
# Game logic
# ---------------------------------------------------------------------------
class HanoiGame:
    def __init__(self, n=3):
        self.reset(n)

    def reset(self, n):
        """Create fresh pegs with n disks on A and an empty history."""
        self.n = n
        # Each peg can hold at most n disks.
        self.pegs = {p: CustomStack(n, f"Peg {p}") for p in PEG_NAMES}
        # History capacity = twice the optimal solution length. Exceeding it
        # is a genuine Stack Overflow, which the program reports.
        self.history = CustomStack(2 * (2 ** n - 1), "Undo History")
        self.moves = 0
        for disk in range(n, 0, -1):     # largest disk at the bottom
            self.pegs["A"].push(disk)

    # -- validation -------------------------------------------------------
    def validate_move(self, src, dst):
        """Return an error message, or None when the move is legal."""
        if src not in self.pegs or dst not in self.pegs:
            return "Invalid peg. Use A, B or C."
        if src == dst:
            return "Invalid move: source and destination are the same peg."
        if self.pegs[src].is_empty():
            return f"Stack Underflow: Peg {src} is empty, nothing to move."
        if self.pegs[dst].is_full():
            return f"Stack Overflow: Peg {dst} is full."
        top_dst = self.pegs[dst].peek()
        if top_dst is not None and self.pegs[src].peek() > top_dst:
            return (f"Rule violation: cannot place disk {self.pegs[src].peek()} "
                    f"on smaller disk {top_dst}.")
        return None

    # -- operations -------------------------------------------------------
    def move(self, src, dst, record=True):
        """Pop from src, push to dst. Returns (ok, message)."""
        error = self.validate_move(src, dst)
        if error:
            return False, error
        if record and self.history.is_full():
            return False, ("Stack Overflow: Undo History is full. "
                           "Undo some moves or start a new game.")
        disk = self.pegs[src].pop()
        self.pegs[dst].push(disk)
        if record:
            self.history.push(src + dst)  # e.g. "AC" = moved from A to C
        self.moves += 1
        return True, f"Moved disk {disk} from Peg {src} to Peg {dst}."

    def undo(self):
        """Reverse the most recent manual move."""
        if self.history.is_empty():
            return False, "Nothing to undo: Undo History stack is empty."
        last = self.history.pop()
        src, dst = last[0], last[1]
        disk = self.pegs[dst].pop()      # the reverse of a legal move is legal
        self.pegs[src].push(disk)
        self.moves -= 1
        return True, f"Undid move: disk {disk} returned from Peg {dst} to Peg {src}."

    def is_solved(self):
        return self.pegs["C"].size() == self.n

    # -- display ----------------------------------------------------------
    def render(self):
        """Draw all three pegs as ASCII towers (built with joins, no append)."""
        width = 2 * self.n + 1

        def cell(peg, level):
            stack = self.pegs[peg]
            if level <= stack.top:
                return ("=" * (2 * stack.items[level] - 1)).center(width)
            return "|".center(width)

        rows = ["   ".join(cell(p, lvl) for p in PEG_NAMES)
                for lvl in range(self.n - 1, -1, -1)]
        base = "   ".join("-" * width for _ in PEG_NAMES)
        names = "   ".join(p.center(width) for p in PEG_NAMES)
        return "\n".join(rows + [base, names])

    def summary(self):
        """Stack contents and peek() of each peg."""
        def line(p):
            s, top = self.pegs[p], self.pegs[p].peek()
            return (f"Peg {p} ({PEG_LABELS[p]:<11}): {s.to_list()!s:<26}"
                    f" peek -> {top if top is not None else 'EMPTY'}")
        h = self.history.peek()
        return "\n".join([line(p) for p in PEG_NAMES] + [
            f"Undo History: {self.history.size()} move(s), "
            f"peek -> {h[0] + '->' + h[1] if h else 'EMPTY'}",
            f"Moves made: {self.moves}   (optimal: {2 ** self.n - 1})"])


# ---------------------------------------------------------------------------
# Recursive auto-solve
# ---------------------------------------------------------------------------
def auto_solve(game):
    """Reset to the current disk count and solve recursively, printing each step."""
    game.reset(game.n)
    print(f"\nAuto-solving {game.n} disk(s): {2 ** game.n - 1} moves needed.")
    print("Initial state:")
    print(game.render())
    step = [0]                           # mutable counter for the nested function

    def hanoi(k, src, aux, dst):
        if k == 0:                       # base case: nothing to move
            return
        hanoi(k - 1, src, dst, aux)      # move k-1 disks out of the way
        _, msg = game.move(src, dst, record=False)
        step[0] += 1
        print(f"\nStep {step[0]}: {msg}")
        print(game.render())
        hanoi(k - 1, aux, src, dst)      # move k-1 disks onto the largest

    hanoi(game.n, "A", "B", "C")
    game.history.clear()                 # auto-solve moves are not undoable
    print(f"\nSolved in {step[0]} moves.")


# ---------------------------------------------------------------------------
# Input helpers (never crash on bad input)
# ---------------------------------------------------------------------------
def read_int(prompt, low, high):
    raw = input(prompt).strip()
    try:
        value = int(raw)
    except ValueError:
        print(f"Invalid input '{raw}': please enter a whole number.")
        return None
    if not low <= value <= high:
        print(f"Out of range: enter a number from {low} to {high}.")
        return None
    return value


def read_peg(prompt):
    raw = input(prompt).strip().upper()
    if raw not in PEG_NAMES:
        print(f"Invalid peg '{raw}': choose A, B or C.")
        return None
    return raw


# ---------------------------------------------------------------------------
# Menu
# ---------------------------------------------------------------------------
MENU = """
========== TOWER OF HANOI SIMULATOR ==========
 1. New Game / Reset Disks (1-8)
 2. Move Disk
 3. Undo Last Move
 4. Display All Stacks & Peek Top Disks
 5. Recursive Auto-Solve (move by move)
 6. Exit
=============================================="""


def main():
    game = HanoiGame(3)
    print("Welcome! A new game with 3 disks has been set up.")
    while True:
        print(MENU)
        choice = read_int("Enter your choice (1-6): ", 1, 6)
        if choice is None:
            continue

        if choice == 1:
            n = read_int(f"Number of disks ({MIN_DISKS}-{MAX_DISKS}): ",
                         MIN_DISKS, MAX_DISKS)
            if n is not None:
                game.reset(n)
                print(f"New game started with {n} disk(s).")
                print(game.render())

        elif choice == 2:
            src = read_peg("Move FROM peg (A/B/C): ")
            if src is None:
                continue
            dst = read_peg("Move TO peg (A/B/C): ")
            if dst is None:
                continue
            ok, msg = game.move(src, dst)
            print(msg)
            if ok:
                print(game.render())
                if game.is_solved():
                    print(f"Congratulations! Solved in {game.moves} moves "
                          f"(optimal is {2 ** game.n - 1}).")

        elif choice == 3:
            ok, msg = game.undo()
            print(msg)
            if ok:
                print(game.render())

        elif choice == 4:
            print(game.render())
            print(game.summary())

        elif choice == 5:
            auto_solve(game)

        elif choice == 6:
            print("Exiting Tower of Hanoi Simulator. Goodbye!")
            break


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nInput ended. Exiting Tower of Hanoi Simulator.")
