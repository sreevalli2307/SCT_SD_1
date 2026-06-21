import tkinter as tk
from tkinter import ttk, messagebox
from game_logic import NumberGuessingGame

game = NumberGuessingGame()

def start_new_game():
    difficulty = difficulty_var.get()
    game.reset_game(difficulty)

    result_label.config(
        text=f"Guess a number between {game.min_num} and {game.max_num}"
    )

    attempts_label.config(text="Attempts: 0")
    guess_entry.delete(0, tk.END)

def check_guess():
    try:
        guess = int(guess_entry.get())

        result = game.check_guess(guess)

        attempts_label.config(
            text=f"Attempts: {game.attempts}"
        )

        if result == "Correct":
            messagebox.showinfo(
                "Congratulations!",
                f"You guessed the number in {game.attempts} attempts!"
            )
            start_new_game()
        else:
            result_label.config(text=result)

    except ValueError:
        messagebox.showerror(
            "Error",
            "Please enter a valid number."
        )

root = tk.Tk()
root.title("Advanced Number Guessing Game")
root.geometry("500x400")
root.resizable(False, False)

title = tk.Label(
    root,
    text="🎯 Number Guessing Game",
    font=("Arial", 20, "bold")
)
title.pack(pady=15)

difficulty_var = tk.StringVar(value="Easy")

tk.Label(
    root,
    text="Select Difficulty",
    font=("Arial", 12)
).pack()

difficulty_menu = ttk.Combobox(
    root,
    textvariable=difficulty_var,
    values=["Easy", "Medium", "Hard"],
    state="readonly"
)
difficulty_menu.pack(pady=5)

tk.Button(
    root,
    text="Start New Game",
    command=start_new_game
).pack(pady=10)

guess_entry = tk.Entry(
    root,
    font=("Arial", 14)
)
guess_entry.pack(pady=10)

tk.Button(
    root,
    text="Submit Guess",
    command=check_guess
).pack()

result_label = tk.Label(
    root,
    text="Click Start New Game",
    font=("Arial", 12)
)
result_label.pack(pady=20)

attempts_label = tk.Label(
    root,
    text="Attempts: 0",
    font=("Arial", 12)
)
attempts_label.pack()

root.mainloop()
