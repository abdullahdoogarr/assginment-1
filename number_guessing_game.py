import random
import tkinter as tk
from tkinter import ttk, messagebox


class NumberGuessingGame:
    def __init__(self, root):
        self.root = root
        root.title("Number Guessing Game")
        root.geometry("760x590")
        root.minsize(680, 540)
        root.configure(bg="#eef2f7")
        self.target = random.randint(1, 100)
        self.attempts = 0
        self.max_attempts = 3
        self.show_hints = tk.BooleanVar(value=True)
        self.guess_var = tk.StringVar()
        self.status_var = tk.StringVar(value="Enter a number between 1 and 100.")
        self.attempt_var = tk.StringVar(value="Attempts: 0 / 3")
        self.create_menu()
        self.create_widgets()

    def create_menu(self):
        # Widget 1: Menu
        bar = tk.Menu(self.root)
        game = tk.Menu(bar, tearoff=0)
        game.add_command(label="New Game", command=self.new_game)
        game.add_separator()
        game.add_command(label="Exit", command=self.root.destroy)
        bar.add_cascade(label="Game", menu=game)
        help_menu = tk.Menu(bar, tearoff=0)
        help_menu.add_command(label="How to Play", command=self.show_help)
        help_menu.add_command(label="About", command=self.show_about)
        bar.add_cascade(label="Help", menu=help_menu)
        self.root.config(menu=bar)

    def create_widgets(self):
        # Widget 2: Frame
        main = tk.Frame(self.root, bg="#eef2f7", padx=24, pady=18)
        main.pack(fill="both", expand=True)
        # Widget 3: Label
        tk.Label(main, text="NUMBER GUESSING GAME", font=("Arial", 21, "bold"),
                 bg="#eef2f7", fg="#172554").pack(pady=(2, 4))
        tk.Label(main, text="Can you find the secret number in only three tries?",
                 font=("Arial", 10), bg="#eef2f7", fg="#475569").pack(pady=(0, 14))
        # Widget 4: LabelFrame
        game_box = tk.LabelFrame(main, text="Your Guess", font=("Arial", 11, "bold"),
                                 bg="white", fg="#1e293b", padx=16, pady=14)
        game_box.pack(fill="x", pady=5)
        # Widget 5: Entry
        tk.Label(game_box, text="Enter a number (1–100):", bg="white").grid(
            row=0, column=0, sticky="w", padx=5, pady=7)
        self.entry = tk.Entry(game_box, textvariable=self.guess_var, width=18,
                              font=("Arial", 12), relief="solid", bd=1)
        self.entry.grid(row=0, column=1, padx=8, pady=7, sticky="w")
        self.entry.bind("<Return>", lambda event: self.check_guess())
        # Widget 6: Button
        self.guess_button = tk.Button(game_box, text="Check Guess", command=self.check_guess,
                                      bg="#2563eb", fg="white", font=("Arial", 10, "bold"),
                                      padx=12, pady=5, cursor="hand2")
        self.guess_button.grid(row=0, column=2, padx=8, pady=7)
        # Widget 7: Checkbutton
        tk.Checkbutton(game_box, text="Show higher/lower hints", variable=self.show_hints,
                       bg="white", activebackground="white").grid(
                           row=1, column=0, columnspan=3, sticky="w", padx=5, pady=5)
        # Widget 8: Radiobutton
        self.text_size = tk.StringVar(value="Normal")
        theme = tk.Frame(game_box, bg="white")
        theme.grid(row=2, column=0, columnspan=3, sticky="w", padx=5, pady=4)
        tk.Label(theme, text="History text size:", bg="white").pack(side="left")
        tk.Radiobutton(theme, text="Normal", variable=self.text_size, value="Normal",
                       command=self.change_text_size, bg="white").pack(side="left")
        tk.Radiobutton(theme, text="Large", variable=self.text_size, value="Large",
                       command=self.change_text_size, bg="white").pack(side="left")
        # Widget 9: Status Label
        self.status = tk.Label(main, textvariable=self.status_var, font=("Arial", 11, "bold"),
                               bg="#eef2f7", fg="#334155", pady=12)
        self.status.pack()
        # Widget 10: Progressbar
        self.progress = ttk.Progressbar(main, orient="horizontal", length=400,
                                        mode="determinate", maximum=3)
        self.progress.pack(fill="x", padx=12, pady=(0, 5))
        tk.Label(main, textvariable=self.attempt_var, bg="#eef2f7",
                 fg="#475569").pack(pady=(0, 8))
        # Widget 11: Spinbox
        info = tk.Frame(main, bg="#eef2f7")
        info.pack(fill="x", pady=4)
        tk.Label(info, text="Maximum attempts:", bg="#eef2f7").pack(side="left")
        self.limit = tk.Spinbox(info, from_=3, to=3, width=4, state="readonly")
        self.limit.pack(side="left", padx=6)
        tk.Label(info, text="Number range: 1 to 100", bg="#eef2f7").pack(side="left", padx=18)
        # Widget 12: Listbox
        history_box = tk.LabelFrame(main, text="Guess History", bg="white",
                                    font=("Arial", 10, "bold"), padx=8, pady=7)
        history_box.pack(fill="both", expand=True, pady=(8, 5))
        list_frame = tk.Frame(history_box, bg="white")
        list_frame.pack(fill="both", expand=True)
        self.history = tk.Listbox(list_frame, height=5, font=("Arial", 9),
                                  activestyle="none", relief="flat")
        self.history.pack(side="left", fill="both", expand=True)
        # Widget 13: Scrollbar
        scroll = tk.Scrollbar(list_frame, command=self.history.yview)
        scroll.pack(side="right", fill="y")
        self.history.config(yscrollcommand=scroll.set)
        # Widget 14: Text
        self.tip = tk.Text(main, height=2, wrap="word", font=("Arial", 8),
                           bg="#e2e8f0", fg="#334155", relief="flat", padx=8, pady=5)
        self.tip.pack(fill="x", pady=(5, 0))
        self.tip.insert("1.0", "Tip: You have 3 attempts. The game will tell you to go higher or lower.")
        self.tip.config(state="disabled")
        # Widget 15: Canvas
        canvas = tk.Canvas(main, height=8, bg="#eef2f7", highlightthickness=0)
        canvas.pack(fill="x", pady=(4, 0))
        canvas.create_rectangle(0, 1, 710, 7, fill="#bfdbfe", outline="")

    def check_guess(self):
        raw = self.guess_var.get().strip()
        if not raw:
            messagebox.showwarning("Missing number", "Please enter a number first.")
            return
        try:
            guess = int(raw)
        except ValueError:
            messagebox.showerror("Invalid input", "Please enter a whole number.")
            return
        if not 1 <= guess <= 100:
            messagebox.showwarning("Out of range", "Enter a number from 1 to 100.")
            return
        if self.attempts >= self.max_attempts:
            return
        self.attempts += 1
        self.progress["value"] = self.attempts
        self.attempt_var.set(f"Attempts: {self.attempts} / 3")
        if guess == self.target:
            result = "Correct! You guessed the number."
            self.status.config(fg="#15803d")
            self.history.insert("end", f"Try {self.attempts}: {guess} — Correct!")
            self.finish()
            messagebox.showinfo("You won!", result)
        elif self.attempts == 3:
            result = f"No attempts left. The number was {self.target}."
            self.status.config(fg="#b91c1c")
            self.history.insert("end", f"Try {self.attempts}: {guess} — Game over")
            self.finish()
            messagebox.showinfo("Game over", result)
        elif guess > self.target:
            result = "Go lower!" if self.show_hints.get() else "Not correct. Try again."
            self.status.config(fg="#b45309")
            self.history.insert("end", f"Try {self.attempts}: {guess} — Too high")
        else:
            result = "Go higher!" if self.show_hints.get() else "Not correct. Try again."
            self.status.config(fg="#b45309")
            self.history.insert("end", f"Try {self.attempts}: {guess} — Too low")
        self.status_var.set(result)
        self.guess_var.set("")
        self.entry.focus_set()

    def finish(self):
        self.guess_button.config(state="disabled")

    def new_game(self):
        self.target = random.randint(1, 100)
        self.attempts = 0
        self.guess_var.set("")
        self.status_var.set("New game started. Enter a number between 1 and 100.")
        self.status.config(fg="#334155")
        self.attempt_var.set("Attempts: 0 / 3")
        self.progress["value"] = 0
        self.history.delete(0, "end")
        self.guess_button.config(state="normal")
        self.entry.focus_set()

    def change_text_size(self):
        size = 12 if self.text_size.get() == "Large" else 9
        self.history.config(font=("Arial", size))

    def show_help(self):
        messagebox.showinfo("How to Play", "Guess the secret number from 1 to 100.\n"
                            "You have 3 attempts. Use the higher/lower hint to help you.")

    def show_about(self):
        messagebox.showinfo("About", "Number Guessing Game\nTkinter widget practice — Week 3 Session 2")


if __name__ == "__main__":
    root = tk.Tk()
    app = NumberGuessingGame(root)
    root.mainloop()
