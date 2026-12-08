from escape_puzzle import EscapePuzzle

class LogicPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__(puzzle_name="Logic Console", answer="15")

    def display_puzzle(self):
        print("===== LOGIC CONSOLE =====")
        print("A security code is multiplied by 3,")
        print("then increased by 12.")
        print("The result is 57.")
        print(" ")
        print("What is the original security code?")

    def check_answer(self, user_answer):
        if self.get_status() or self.is_locked_out():
            return False

        cleaned_answer = user_answer.strip()

        try:
            parsed_number = int(cleaned_answer)
        except ValueError:
            self.record_attempt()
            return False

        if self.is_correct(str(parsed_number)):
            self.mark_solved()
            return True
        
        self.record_attempt()
        return False