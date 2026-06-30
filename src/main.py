import tkinter as tk

window = tk.Tk()

window.title("Stirling Judo Match Logger")
window.geometry("800x500")
window.configure(bg="#f5f5f5")

title = tk.Label(
    window,
    text="🥋 Stirling Judo Match Logger",
    font=("Arial", 24, "bold"),
    bg="#f5f5f5"
)

subtitle = tk.Label(
    window,
    text="University of Stirling Judo Club",
    font=("Arial", 14),
    bg="#f5f5f5"
)

title.pack(pady=30)
subtitle.pack()

version = tk.Label(
    window,
    text="Version 2.0 alpha",
    font=("Arial", 10),
    bg="#f5f5f5"
)
version.pack()

import_button = tk.Button(
    window,
    text="📂 Import Competition",
    font=("FS Maja", 14,"bold"),
    bg="#006938",
    fg="#ffffff"
)
import_button.pack(pady=20)

import_button = tk.Button(
    window,
    text="▶ Start Live Monitoring",
    font=("FS Maja", 14,"bold"),
    bg="#006938",
    fg="#ffffff"
)
import_button.pack(pady=20)

window.mainloop()