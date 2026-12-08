from escape_puzzle import EscapePuzzle


class CodeVault(EscapePuzzle):
    def __init__(self):
        # Initialize parent attributes with puzzle name and secret 4-digit code
        super().__init__("Final Security Lock", "5152")

    def display_puzzle(self):
        print("===== FINAL SECURITY LOCK =====")
        print("Combine the following clues:")
        print("1. Number of letters in the decoded message from Puzzle 1.")
        print("2. Original security code from Puzzle 2.")
        print("3. Number of puzzles before this vault.")
        print("Enter the final four-digit code.")

    def check_answer(self, user_answer):
        # 1. Stop if already solved or locked out
        if self.get_status() or self.is_locked_out():
            return False

        # 2. Remove leading and trailing spaces
        cleaned_answer = str(user_answer).strip()

        # 3. Verify exactly 4 characters and that all characters are digits
        if len(cleaned_answer) != 4 or not cleaned_answer.isdigit():
            self.record_attempt()
            return False

        # 4. Compare against the stored private answer using parent helper method
        if self.is_correct(cleaned_answer):
            self.mark_solved()
            return True
        else:
            self.record_attempt()
            return False