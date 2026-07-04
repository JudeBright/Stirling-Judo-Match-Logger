import tkinter as tk
from tkinter import filedialog

WINDOW_TITLE = "Stirling Judo Match Logger"
WINDOW_SIZE = "800x500"
BACKGROUND = "#f5f5f5"
STIRLING_GREEN = "#006938"
BUTTON_FONT = ("FS Maja", 14, "bold")
TITLE_FONT = ("Arial", 24, "bold")
SUBTITLE_FONT = ("Arial", 14)
VERSION_FONT = ("Arial", 10)
STATUS_FONT = ("Arial", 12)
BUTTON_WIDTH = 25


def create_label(parent, text, font, bg=BACKGROUND):
    return tk.Label(parent, text=text, font=font, bg=bg)


def show_status_message(status_label, message):
    status_label.config(text=message)


def import_video(window, status_label):
    video_path = filedialog.askopenfilename(
        title="Select Competition Video",
        filetypes=[
            ("Video Files", "*.mp4 *.mov *.avi *.mkv"),
            ("All Files", "*.*"),
        ],
    )

    if video_path:
        show_status_message(status_label, f"Loaded: {video_path}")
    else:
        show_status_message(status_label, "No file selected.")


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
        command=lambda: import_video(window, status_label),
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