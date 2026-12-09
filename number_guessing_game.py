
import tkinter as tk
import random

# ---------------- GAME SETTINGS ----------------

MIN_NUMBER = 1
MAX_NUMBER = 100

secret_number = random.randint(MIN_NUMBER, MAX_NUMBER)
attempts = 0

# ---------------- MAIN WINDOW ----------------

root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("520x650")
root.resizable(False, False)
root.configure(bg="#101827")

# ---------------- FUNCTIONS ----------------

def check_guess(event=None):
    global attempts, secret_number

    try:
        guess = int(guess_entry.get())

        # Validate input range
        if guess < MIN_NUMBER or guess > MAX_NUMBER:
            result_label.config(
                text="Enter a number between 1 and 100!",
                fg="#FBBF24"
            )
            return

        # Increase attempt counter
        attempts += 1
        attempts_label.config(text=f"Attempts: {attempts}")

        # Save the current secret number for comparison
        current_secret = secret_number

        # Display the current secret number
        secret_label.config(
            text=f"Previous Secret Number: {current_secret}"
        )

        # Compare guess with current secret number
        if guess < current_secret:
            result_label.config(
                text="Too Low! Your guess was smaller.",
                fg="#FBBF24"
            )

        elif guess > current_secret:
            result_label.config(
                text="Too High! Your guess was bigger.",
                fg="#FB7185"
            )

        else:
            result_label.config(
                text="You matched the secret number!",
                fg="#34D399"
            )

        # Generate a NEW secret number after every valid guess
        secret_number = random.randint(MIN_NUMBER, MAX_NUMBER)

        next_number_label.config(
            text="Next Secret Number: Hidden"
        )

        guess_entry.delete(0, tk.END)
        guess_entry.focus()

    except ValueError:
        result_label.config(
            text="Please enter a valid whole number!",
            fg="#FB7185"
        )
        guess_entry.delete(0, tk.END)


def new_game():
    global secret_number, attempts

    # Generate a new secret number
    secret_number = random.randint(MIN_NUMBER, MAX_NUMBER)
    attempts = 0

    # Reset interface
    secret_label.config(text="Previous Secret Number: None")
    next_number_label.config(text="Next Secret Number: Hidden")
    attempts_label.config(text="Attempts: 0")

    result_label.config(
        text="New game started! Make your first guess.",
        fg="#60A5FA"
    )

    guess_entry.delete(0, tk.END)
    guess_entry.focus()


# ---------------- HEADER ----------------

title_label = tk.Label(
    root,
    text="NUMBER GUESSING GAME",
    font=("Arial", 21, "bold"),
    bg="#101827",
    fg="#60A5FA"
)
title_label.pack(pady=(30, 10))

subtitle_label = tk.Label(
    root,
    text="Guess the changing secret number!",
    font=("Arial", 11),
    bg="#101827",
    fg="#CBD5E1"
)
subtitle_label.pack(pady=5)

# ---------------- GAME CARD ----------------

card = tk.Frame(
    root,
    bg="#1E293B",
    padx=30,
    pady=25
)
card.pack(padx=35, pady=25, fill="both")

instruction_label = tk.Label(
    card,
    text="Enter a number between 1 and 100",
    font=("Arial", 11),
    bg="#1E293B",
    fg="#E2E8F0"
)
instruction_label.pack(pady=12)

# ---------------- PREVIOUS SECRET NUMBER ----------------

secret_label = tk.Label(
    card,
    text="Previous Secret Number: None",
    font=("Arial", 15, "bold"),
    bg="#1E293B",
    fg="#A78BFA"
)
secret_label.pack(pady=12)

# ---------------- NEXT SECRET NUMBER ----------------

next_number_label = tk.Label(
    card,
    text="Next Secret Number: Hidden",
    font=("Arial", 11),
    bg="#1E293B",
    fg="#94A3B8"
)
next_number_label.pack(pady=8)

# ---------------- ATTEMPT COUNTER ----------------

attempts_label = tk.Label(
    card,
    text="Attempts: 0",
    font=("Arial", 16, "bold"),
    bg="#1E293B",
    fg="#34D399"
)
attempts_label.pack(pady=12)

# ---------------- INPUT FIELD ----------------

guess_entry = tk.Entry(
    card,
    font=("Arial", 20),
    justify="center",
    width=12,
    bg="#334155",
    fg="white",
    insertbackground="white",
    relief="flat"
)
guess_entry.pack(pady=15, ipady=8)
guess_entry.focus()

# ---------------- GUESS BUTTON ----------------

guess_button = tk.Button(
    card,
    text="CHECK MY GUESS",
    font=("Arial", 12, "bold"),
    bg="#2563EB",
    fg="white",
    activebackground="#1D4ED8",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    command=check_guess,
    padx=20,
    pady=12
)
guess_button.pack(pady=12)

# ---------------- RESULT MESSAGE ----------------

result_label = tk.Label(
    card,
    text="Enter your first guess!",
    font=("Arial", 11, "bold"),
    bg="#1E293B",
    fg="#60A5FA",
    wraplength=380
)
result_label.pack(pady=20)

# ---------------- NEW GAME BUTTON ----------------

restart_button = tk.Button(
    card,
    text="↻ NEW GAME",
    font=("Arial", 11, "bold"),
    bg="#475569",
    fg="white",
    activebackground="#64748B",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    command=new_game,
    padx=20,
    pady=10
)
restart_button.pack(pady=10)

# ---------------- FOOTER ----------------

footer_label = tk.Label(
    root,
    text="Built with Python & Tkinter",
    font=("Arial", 9),
    bg="#101827",
    fg="#94A3B8"
)
footer_label.pack(pady=10)

# ---------------- KEYBOARD SUPPORT ----------------

root.bind("<Return>", check_guess)

# ---------------- RUN APPLICATION ----------------

root.mainloop()