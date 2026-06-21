import random

class NumberGuessingGame:

    def __init__(self):
        self.reset_game("Easy")

    def reset_game(self, difficulty):

        levels = {
            "Easy": (1, 50),
            "Medium": (1, 100),
            "Hard": (1, 500)
        }

        self.min_num, self.max_num = levels[difficulty]
        self.secret_number = random.randint(
            self.min_num,
            self.max_num
        )

        self.attempts = 0

    def check_guess(self, guess):

        self.attempts += 1

        if guess < self.secret_number:
            return "📉 Too Low"

        elif guess > self.secret_number:
            return "📈 Too High"

        else:
            return "Correct"
        