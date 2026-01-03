import random
import tkinter as tk
from PIL import Image, ImageTk

# Main window
root = tk.Tk()
root.title("Colorful Dice Roller")
root.geometry("380x360")
root.resizable(True, True)
root.config(bg="#0f172a")  # Dark blue background

# Header frame
header = tk.Frame(root, bg="#2563eb", height=60)
header.pack(fill="x")

title_label = tk.Label(
    header,
    text="🎲 Dice Roller",
    font=("Segoe UI", 18, "bold"),
    bg="#2563eb",
    fg="white"
)
title_label.pack(pady=12)

# Content frame
content = tk.Frame(root, bg="#0f172a")
content.pack(expand=True)

# Instruction text
result_label = tk.Label(
    content,
    text="Click the button to roll the dice",
    font=("Segoe UI", 12),
    bg="#0f172a",
    fg="#e5e7eb"
)
result_label.pack(pady=15)

# Dice image label (empty initially)
dice_label = tk.Label(content, bg="#0f172a")
dice_label.pack(pady=10)

# Load dice images
dice_images = []
for i in range(1, 7):
    img = Image.open(f"dice{i}.png")
    img = img.resize((110, 110))
    dice_images.append(ImageTk.PhotoImage(img))

# Roll dice function
def roll_dice():
    number = random.randint(1, 6)
    dice_label.config(image=dice_images[number - 1])
    result_label.config(
        text=f"You rolled a {number}!",
        fg="#22c55e"
    )

# Buttons frame
buttons = tk.Frame(content, bg="#0f172a")
buttons.pack(pady=20)

# Roll Dice button
roll_button = tk.Button(
    buttons,
    text="Roll Dice",
    font=("Segoe UI", 11, "bold"),
    bg="#22c55e",
    fg="white",
    activebackground="#16a34a",
    activeforeground="white",
    width=12,
    relief="flat",
    command=roll_dice
)
roll_button.grid(row=0, column=0, padx=10)

# Exit button
exit_button = tk.Button(
    buttons,
    text="Exit",
    font=("Segoe UI", 11, "bold"),
    bg="#ef4444",
    fg="white",
    activebackground="#dc2626",
    activeforeground="white",
    width=12,
    relief="flat",
    command=root.destroy
)
exit_button.grid(row=0, column=1, padx=10)

root.mainloop()
