import tkinter as tk
from constants import *
from file_handler import import_video

def create_label(parent, text, font, bg=BACKGROUND):
    return tk.Label(parent, text=text, font=font, bg=bg)
def build_ui():
    window = tk.Tk()
    window.title(WINDOW_TITLE)
    window.geometry(WINDOW_SIZE)
    window.configure(bg=BACKGROUND)
    

    title = create_label(window, "🥋 Stirling Judo Match Logger", TITLE_FONT)
    title.pack(pady=30)

    subtitle = create_label(window, "University of Stirling Judo Club", SUBTITLE_FONT)
    subtitle.pack()

    version = create_label(window, "Version 0.2 alpha", VERSION_FONT)
    version.pack()

    status_label = create_label(window, "", STATUS_FONT)
    status_label.pack(pady=5)

    import_button = tk.Button(
        window,
        text="📂 Import Competition",
        command=lambda: import_video(status_label),
        font=BUTTON_FONT,
        bg=STIRLING_GREEN,
        fg="white",
        width=BUTTON_WIDTH,
    )
    import_button.pack(pady=20)

    live_button = tk.Button(
        window,
        text="▶ Start Live Monitoring",
        font=BUTTON_FONT,
        bg=STIRLING_GREEN,
        fg="white",
        width=BUTTON_WIDTH,
    )
    live_button.pack(pady=20)

    return window

if __name__ == "__main__":
    root = build_ui()
    root.mainloop()
