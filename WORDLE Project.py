import os
import random as r
import tkinter as tk

# Colors
BG_GREEN = "#00C851"
BG_YELLOW = "#FFBB33"
BG_GRAY = "#9E9E9E"
BG_WHITE = "#FFFFFF"
FG_WHITE = "#FFFFFF"
SHAKE_DISTANCE = 5
SHAKE_DURATION = 50
ANIM_DELAY = 80

max_attempts = 6

def load_words():
    try:
        with open("words.txt", "r") as file:
            words = [line.strip().upper() for line in file if len(line.strip()) == 5 and line.strip().isalpha()]
            if not words:
                raise ValueError("Word list is empty or invalid.")
            return words
    except FileNotFoundError:
        print("Error: 'words.txt' file not found.")
        return ["ERROR"]
    except Exception as e:
        print(f"Error loading words: {e}")
        return ["ERROR"]

WORDS = load_words()
correct = r.choice(WORDS)
result_lines = []

# GUI Setup
root = tk.Tk()
root.title("WORDLE")
root.geometry("600x700")
root.configure(bg="black")

# Centered main frame
main_frame = tk.Frame(root, bg="black")
main_frame.pack(expand=True)

# Title (optional)
title = tk.Label(main_frame, text="WORDLE", font=("Helvetica", 24, "bold"), fg="white", bg="black")
title.pack(pady=(10, 20))

# Box container
box_frame = tk.Frame(main_frame, bg="black")
box_frame.pack(pady=10)

label_list = [[tk.Label(box_frame, text='', width=4, height=2,
                        font=("Helvetica", 16, 'bold'), relief=tk.GROOVE,
                        bg=BG_WHITE, bd=6, padx=5, pady=5)
               for _ in range(max_attempts)] for _ in range(5)]

for i, labels in enumerate(label_list):
    for j, label in enumerate(labels):
        label.grid(row=j, column=i, padx=5)

# Entry
entry = tk.Entry(main_frame, font=("Helvetica", 16), justify="center", width=10)
entry.pack(pady=10)
entry.focus_set()

# Result label
result_label = tk.Label(main_frame, text="", font=("Helvetica", 16, "bold"), bg="black", fg="white")
result_label.pack(pady=5)

# Attempts left label
attempts_left = max_attempts
attempts_label = tk.Label(main_frame, text=f"Attempts left: {attempts_left}", font=("Helvetica", 16, "bold"), bg="black", fg="white")
attempts_label.pack(pady=5)

# Animations
def shake_widget(widget):
    def move(offset=SHAKE_DISTANCE, count=0):
        if count >= 6:
            widget.place_configure(x=0)
            return
        widget.place_configure(x=offset if count % 2 == 0 else -offset)
        root.after(SHAKE_DURATION, move, offset, count + 1)

    widget.place(in_=main_frame, relx=0.5, x=0, rely=0.35, anchor="center")
    move()
# Animation to flip boxes
def flip_boxes_animation():
    global label_list
    for j in range(len(result_lines)):
        for i in range(len(label_list)):
            letter, color = result_lines[j][i]
            label = label_list[i][j]
            label.config(text='', bg='white', fg='black')
            root.update_idletasks()
            root.after(ANIM_DELAY)
            label.config(text=letter, bg=color, fg=FG_WHITE)

def show_confetti_animation():
    for i in range(10):
        rand_x = r.randint(100, 500)
        rand_y = r.randint(100, 400)
        sparkle = tk.Label(root, text="✨", fg=r.choice(["#ff0", "#f0f", "#0ff"]), bg="black", font=("Helvetica", 14))
        sparkle.place(x=rand_x, y=rand_y)
        root.after(1000, sparkle.destroy)

# Game logic
def check_guess():
    global correct, attempts_left

    guess = entry.get().upper()
    if len(guess) != 5 or not guess.isalpha():
        result_label.config(text="Enter a valid 5-letter word!")
        shake_widget(entry)
        return

    result_line = []
    for i, letter in enumerate(guess):
        if guess[i] == correct[i]:
            result_line.append((letter, BG_GREEN))
        elif letter in correct:
            result_line.append((letter, BG_YELLOW))
        else:
            result_line.append((letter, BG_GRAY))

    result_lines.append(result_line)
    flip_boxes_animation()

    if guess == correct:
        result_label.config(text='🎉 You Win !! 🎉')
        show_confetti_animation()
        disable_widgets()
    else:
        entry.delete(0, tk.END)
        attempts_left -= 1
        attempts_label.config(text=f'Attempts left: {attempts_left}')
        if attempts_left == 0:
            result_label.config(text=f'Out of attempts! The word was {correct}')
            disable_widgets()

def reset_game():
    global correct, attempts_left, result_lines
    correct = r.choice(WORDS)
    attempts_left = max_attempts
    result_lines.clear()

    for labels in label_list:
        for label in labels:
            label.config(text='', bg=BG_WHITE)

    result_label.config(text="")
    attempts_label.config(text=f"Attempts left: {attempts_left}")
    entry.delete(0, tk.END)
    enable_widgets()

def disable_widgets():
    entry.config(state=tk.DISABLED)
    check_button.config(state=tk.DISABLED)

def enable_widgets():
    entry.config(state=tk.NORMAL)
    check_button.config(state=tk.NORMAL)

# Buttons
check_button = tk.Button(main_frame, text="Check", command=check_guess, font=("Helvetica", 14), width=10)
check_button.pack(pady=10)

reset_button = tk.Button(main_frame, text="Reset", command=reset_game, font=("Helvetica", 14), width=10)
reset_button.pack()

# Bind Enter key
root.bind('<Return>', lambda event=None: check_guess())

# Start GUI
root.mainloop()
