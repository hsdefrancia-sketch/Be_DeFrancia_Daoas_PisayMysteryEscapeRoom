from cipher_puzzle import CipherPuzzle
from logic_puzzle import LogicPuzzle
from code_vault import CodeVault

cipher_terminal = CipherPuzzle()
logic_console = LogicPuzzle()
final_vault = CodeVault()

escape_puzzles = [cipher_terminal, logic_console, final_vault]


def run_puzzle(puzzle):
    puzzle.display_puzzle()
    user_answer = input("Enter your answer: ")
    is_solved = puzzle.check_answer(user_answer)

    if is_solved:
        print("Correct! Puzzle solved.")
    else:
        attempts = puzzle.get_attempts()
        remaining = 3 - attempts
        print(f"Incorrect answer! Incorrect attempts: {attempts}/3 | Remaining attempts: {remaining}")
        if puzzle.is_locked_out():
            print("SECURITY WARNING: Maximum incorrect attempts reached! This puzzle is now permanently locked.")

    return is_solved

def get_current_puzzle():
    for puzzle in escape_puzzles:
        if not puzzle.get_status():
            return puzzle
    return None

def view_progress():
    print("===== PUZZLE PROGRESS =====")
    found_current = False

    for index, puzzle in enumerate(escape_puzzles, start=1):
        if puzzle.get_status():
            status = "SOLVED"
        elif not found_current:
            found_current = True
            if puzzle.is_locked_out():
                status = "SECURITY LOCKED"
            else:
                status = "AVAILABLE"
        else:
            status = "LOCKED"

        print(f"{index}. {puzzle.puzzle_name} - {status}")


# Step 12 - Display Incorrect Attempt Records
def view_attempts():
    print("===== INCORRECT ATTEMPTS =====")
    total_attempts = 0

    for puzzle in escape_puzzles:
        attempts = puzzle.get_attempts()
        total_attempts += attempts
        print(f"{puzzle.puzzle_name}: {attempts}")

    print(f"Total Incorrect Attempts: {total_attempts}")


def solve_current_puzzle():
    current_puzzle = get_current_puzzle()

    if current_puzzle is None:
        print("ESCAPE SUCCESSFUL!")
        print("You have unlocked the laboratory!")
        print("====================================")
        return

    if current_puzzle.is_locked_out():
        print("SECURITY WARNING: This puzzle is permanently locked. You cannot proceed.")
        return

    solved = run_puzzle(current_puzzle)

    if solved:
        if get_current_puzzle() is not None:
            print("The next puzzle is now available!")
        else:
            print("ESCAPE SUCCESSFUL!")
            print("You have unlocked the laboratory!")
            print("====================================")