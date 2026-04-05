import tkinter as tk
import random

# Create main window
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("400x350")

choices = ["Rock", "Paper", "Scissors"]

# Function to play game
def play(user_choice):
    computer_choice = random.choice(choices)

    if user_choice == computer_choice:
        result = "It's a Draw!"
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        result = "You Win! 🎉"
    else:
        result = "Computer Wins! 🤖"

    user_label.config(text="You: " + user_choice)
    comp_label.config(text="Computer: " + computer_choice)
    result_label.config(text=result)

# Reset function
def reset():
    user_label.config(text="You: ")
    comp_label.config(text="Computer: ")
    result_label.config(text="")

# Title
title = tk.Label(root, text="Rock Paper Scissors", font=("Arial", 18, "bold"))
title.pack()

# Labels
user_label = tk.Label(root, text="You: ", font=("Arial", 14))
user_label.pack()

comp_label = tk.Label(root, text="Computer: ", font=("Arial", 14))
comp_label.pack()

result_label = tk.Label(root, text="", font=("Arial", 16, "bold"))
result_label.pack()

# Frame for buttons
frame = tk.Frame(root)
frame.pack()

# Buttons
tk.Button(frame, text="Rock 🪨", width=12, font=("Arial", 12), command=lambda: play("Rock")).grid(row=0, column=0)
tk.Button(frame, text="Paper 📄", width=12, font=("Arial", 12), command=lambda: play("Paper")).grid(row=0, column=1)

tk.Button(frame, text="Scissors ✂️", width=12, font=("Arial", 12), command=lambda: play("Scissors")).grid(row=0, column=2)

# Reset button
tk.Button(root, text="Play Again", font=("Arial", 12), command=reset).pack()

# Run app
root.mainloop()