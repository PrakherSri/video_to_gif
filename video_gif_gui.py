import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import threading, os

from gif_splitter import split_and_convert
from zip_exporter import export_zip

# Global cancel flag
cancel_flag = False

# Theme colors
BG_COLOR = "#1e1e2f"
FG_COLOR = "#f0f0f0"
ACCENT_COLOR = "#4ecdc4"
FONT = ("Segoe UI", 11)

def browse_file():
    path = filedialog.askopenfilename(filetypes=[("Video files", "*.mp4 *.mov *.avi")])
    if path:
        input_path.set(path)

def convert_video():
    global cancel_flag
    cancel_flag = False
    progress_label.config(text="Converting...")
    progress_bar.start()

    def task():
        try:
            print("Starting conversion...")
            path = input_path.get()
            duration = int(duration_var.get())
            output_dir = os.path.join(os.path.dirname(path), "gifs")
            zip_path = os.path.join(output_dir, "GIFs.zip")

            gif_paths = split_and_convert(path, duration, output_dir, auto_delete=True)
            print(f"Generated {len(gif_paths)} GIFs")

            if cancel_flag:
                progress_label.config(text="Cancelled.")
                return

            export_zip(gif_paths, zip_path)
            progress_label.config(text=f"✅ Done! {len(gif_paths)} GIFs zipped.")
        except Exception as e:
            print(f"Error: {e}")
            progress_label.config(text="❌ Error")
            messagebox.showerror("Error", str(e))
        finally:
            progress_bar.stop()
            print("Conversion thread finished.")


    threading.Thread(target=task).start()

def cancel_conversion():
    global cancel_flag
    cancel_flag = True
    progress_label.config(text="Cancelling...")

# GUI setup
root = tk.Tk()
root.title("🎞️ Video to GIF Splitter")
root.geometry("480x400")
root.configure(bg=BG_COLOR)

style = ttk.Style()
style.theme_use("clam")
style.configure("TButton", font=FONT, padding=6, background=ACCENT_COLOR, foreground="black")
style.configure("TLabel", background=BG_COLOR, foreground=FG_COLOR, font=FONT)
style.configure("TEntry", padding=5)
style.configure("TProgressbar", thickness=10, troughcolor="#333", background=ACCENT_COLOR)

input_path = tk.StringVar()
duration_var = tk.StringVar(value="5")

# Layout
frame = ttk.Frame(root, padding=20)
frame.pack(expand=True)

ttk.Label(frame, text="🎬 Select Video File").pack(anchor="w", pady=(0, 5))
entry = ttk.Entry(frame, textvariable=input_path, width=50)
entry.pack(fill="x")
ttk.Button(frame, text="Browse", command=browse_file).pack(pady=5)

ttk.Label(frame, text="⏱️ GIF Duration (seconds)").pack(anchor="w", pady=(15, 5))
ttk.OptionMenu(frame, duration_var, "5", "2", "5", "10", "15").pack()

ttk.Button(frame, text="Convert to GIFs", command=convert_video).pack(pady=15)
ttk.Button(frame, text="Cancel", command=cancel_conversion).pack()

progress_bar = ttk.Progressbar(frame, mode="indeterminate", length=300)
progress_bar.pack(pady=10)

progress_label = ttk.Label(frame, text="")
progress_label.pack()

root.mainloop()