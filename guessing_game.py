import tkinter as tk
from tkinter import messagebox
import random
import time

class GuessingGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Number Guessing Game")
        self.root.geometry("500x450")
        self.root.resizable(False, False)

        self.number = 0
        self.attempts = 0
        self.max_number = 100
        self.start_time = time.time()

        title = tk.Label(
            root,
            text="🎯 Number Guessing Game",
            font=("Arial", 20, "bold")
        )
        title.pack(pady=10)

        tk.Label(root, text="Select Difficulty", font=("Arial", 12)).pack()

        self.difficulty = tk.StringVar(value="Medium")

        tk.OptionMenu(
            root,
            self.difficulty,
            "Easy",
            "Medium",
            "Hard"
        ).pack()

        tk.Button(
            root,
            text="Start New Game",
            command=self.start_game,
            font=("Arial", 11)
        ).pack(pady=10)

        self.info_label = tk.Label(
            root,
            text="Click 'Start New Game'",
            font=("Arial", 12)
        )
        self.info_label.pack()

        self.entry = tk.Entry(root, font=("Arial", 14))
        self.entry.pack(pady=10)

        tk.Button(
            root,
            text="Submit Guess",
            command=self.check_guess,
            font=("Arial", 12)
        ).pack()

        self.result_label = tk.Label(
            root,
            text="",
            font=("Arial", 12, "bold")
        )
        self.result_label.pack(pady=10)

        self.attempt_label = tk.Label(
            root,
            text="Attempts: 0",
            font=("Arial", 11)
        )
        self.attempt_label.pack()

        self.timer_label = tk.Label(
            root,
            text="Time: 0 sec",
            font=("Arial", 11)
        )
        self.timer_label.pack()

        self.score_label = tk.Label(
            root,
            text="Score: 0",
            font=("Arial", 11)
        )
        self.score_label.pack()

        self.update_timer()

    def start_game(self):
        level = self.difficulty.get()

        if level == "Easy":
            self.max_number = 50
        elif level == "Medium":
            self.max_number = 100
        else:
            self.max_number = 500

        self.number = random.randint(1, self.max_number)
        self.attempts = 0
        self.start_time = time.time()

        self.info_label.config(
            text=f"Guess a number between 1 and {self.max_number}"
        )

        self.result_label.config(text="")
        self.attempt_label.config(text="Attempts: 0")
        self.score_label.config(text="Score: 0")
        self.entry.delete(0, tk.END)

    def check_guess(self):
        try:
            guess = int(self.entry.get())
        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Please enter a valid number!"
            )
            return

        self.attempts += 1
        self.attempt_label.config(
            text=f"Attempts: {self.attempts}"
        )

        difference = abs(guess - self.number)

        if guess < self.number:
            if difference <= 5:
                self.result_label.config(
                    text="⬆ Too Low! Very Close!"
                )
            else:
                self.result_label.config(
                    text="⬆ Too Low!"
                )

        elif guess > self.number:
            if difference <= 5:
                self.result_label.config(
                    text="⬇ Too High! Very Close!"
                )
            else:
                self.result_label.config(
                    text="⬇ Too High!"
                )

        else:
            elapsed = round(
                time.time() - self.start_time,
                2
            )

            score = max(
                100 - (self.attempts * 5),
                0
            )

            self.score_label.config(
                text=f"Score: {score}"
            )

            messagebox.showinfo(
                "Congratulations!",
                f"You guessed correctly!\n\n"
                f"Attempts: {self.attempts}\n"
                f"Time Taken: {elapsed} sec\n"
                f"Score: {score}"
            )

    def update_timer(self):
        elapsed = int(
            time.time() - self.start_time
        )

        self.timer_label.config(
            text=f"Time: {elapsed} sec"
        )

        self.root.after(
            1000,
            self.update_timer
        )
        print("Program started")

root = tk.Tk()
app = GuessingGame(root)
root.mainloop()
