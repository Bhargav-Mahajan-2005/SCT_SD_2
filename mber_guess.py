import tkinter as tk
from tkinter import messagebox
import random

# Generate a random number
secret_number = random.randint(1, 100)
attempts = 0

def check_guess():
    global attempts

    try:
        guess = int(entry.get())
        attempts += 1

        if guess < secret_number:
            result_label.config(text="Too Low! Try Again.")
        elif guess > secret_number:
            result_label.config(text="Too High! Try Again.")
        else:
            messagebox.showinfo(
                "Congratulations!",
                f"You guessed the number in {attempts} attempts!"
            )
            reset_game()

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number!")

def reset_game():
    global secret_number, attempts
    secret_number = random.randint(1, 100)
    attempts = 0
    entry.delete(0, tk.END)
    result_label.config(text="New Game Started!")

# GUI Window
root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("400x300")

title = tk.Label(
    root,
    text="Number Guessing Game",
    font=("Arial", 16, "bold")
)
title.pack(pady=10)

instruction = tk.Label(
    root,
    text="Guess a number between 1 and 100"
)
instruction.pack()

entry = tk.Entry(root, width=20)
entry.pack(pady=10)

guess_btn = tk.Button(
    root,
    text="Check Guess",
    command=check_guess
)
guess_btn.pack(pady=5)

reset_btn = tk.Button(
    root,
    text="New Game",
    command=reset_game
)
reset_btn.pack(pady=5)

result_label = tk.Label(
    root,
    text="Start guessing!",
    font=("Arial", 12)
)
result_label.pack(pady=20)

root.mainloop()