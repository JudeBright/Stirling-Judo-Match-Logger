
from tkinter import filedialog

def import_video(status_label):
    
    video_path = filedialog.askopenfilename(
        title="Select Competition Video",
        filetypes=[
            ("Video Files", "*.mp4 *.mov *.avi *.mkv"),
            ("All Files", "*.*"),
            
        ],
    )
    if video_path:
        status_label.config(text=f"Loaded: {video_path}")
    else:
        status_label.config(text="No file selected.")
        

    