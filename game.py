import tkinter as tk
from tkinter import messagebox
import random

# Main window
root = tk.Tk()
root.title("Memory Puzzle Game")
root.geometry("500x550")

# Game settings
symbols = list("AABBCCDDEEFFGGHH")  # 8 pairs of symbols
random.shuffle(symbols)

buttons = []
revealed = []
matched = []

time_left = 60
score = 0
locked = False #Prevent clicking while checking cards

# Timer Label
timer_label = tk.Label(root, text=f"Time: {time_left}", font=("Arial", 14))
timer_label.pack(pady=10)

# Score Label
score_label = tk.Label(root, text=f"Score: {score}", font=("Arial", 14))
score_label.pack()

# Frame for cards
frame = tk.Frame(root)
frame.pack(pady=20)


def update_timer():
    global time_left

    if time_left > 0:
        time_left -= 1
        timer_label.config(text=f"Time: {time_left}")
        root.after(1000, update_timer)
    else:
        messagebox.showinfo("Game Over", "Time's up!")
        root.destroy()


def check_match():
    global score, locked

    if len(revealed) != 2:
        locked = False
        return
    
    first, second = revealed

    if symbols[first] == symbols[second]:
        matched.extend([first, second])
        score += 10
        score_label.config(text=f"Score: {score}")

        # Disable matched buttons
        buttons[first].config(state="disabled", disabledforeground="green")
        buttons[second].config(state="disabled", disabledforeground="green")

        if len(matched) == len(symbols):
            messagebox.showinfo(
                "Congratulations!",
                f"You matched all pairs!\nScore: {score}"
            )
            root.destroy()

    else:
        buttons[first].config(text="")
        buttons[second].config(text="")

    revealed.clear()
    locked = False

def reveal_card(index):
    global locked

    #ignore clicks while checking 
    if locked:
        return
    
    if index in matched or index in revealed:
        return

    buttons[index].config(text=symbols[index])

    revealed.append(index)

    if len(revealed) == 2:
        locked = True
        root.after(700, check_match)


# Create cards
for i in range(16):
    btn = tk.Button(
        frame,
        text="",
        width=8,
        height=4,
        font=("Arial", 14),
        command=lambda i=i: reveal_card(i)
    )

    btn.grid(row=i // 4, column=i % 4, padx=5, pady=5)
    buttons.append(btn)

# Start timer
update_timer()

root.mainloop()