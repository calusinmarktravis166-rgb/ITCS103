import tkinter as tk

window = tk.Tk()
window.title("Mark Travis's Profile")
window.geometry("600x600")
window.configure(bg="black")

title = tk.Label(
    window,
    text="Student Profile",
    font=("Arial", 28, "bold"),
    bg="black",
    fg="white"
)
title.pack(pady=20)

frame = tk.Frame(window, bg="black")
frame.pack(anchor="w", padx=40)

details = [
    ("Name", "Mark Travis Calusin"),
    ("Age", "18 years old"),
    ("Course", "BSIT"),
    ("Birthday", "April 25, 2007"),
]

for label, value in details:
    tk.Label(
        frame,
        text=f"{label} : {value}",
        font=("Arial", 14),
        bg="black",
        fg="white",
        anchor="w"
    ).pack(anchor="w", pady=5)

tk.Label(
    frame,
    text="Motto :",
    font=("Arial", 14),
    bg="black",
    fg="white",
    anchor="w"
).pack(anchor="w", pady=(20, 5))

tk.Label(
    frame,
    text="Do it anyway—fear and fatigue don’t decide your future.",
    font=("Arial", 13, "italic"),
    bg="black",
    fg="white",
    wraplength=500,
    justify="left"
).pack(anchor="w")

window.mainloop()
