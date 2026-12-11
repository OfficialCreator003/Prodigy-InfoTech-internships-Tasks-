"""
Task-04: Simple In-App Key Logger (Educational Demo)
-----------------------------------------------------
This is a SAFE, CONTAINED demo for learning how input events and event
logging work. It does NOT capture system-wide keystrokes and does NOT run
in the background or hide itself.

How it works:
- A Tkinter window opens with a text box.
- Keys are logged ONLY while this window has focus and you type inside it.
- Click "Start" to begin logging, "Stop" to stop.
- Logged keys are written to 'keylog_output.txt' in the same folder as this
  script.
- Common password-related fields are not applicable here since this app
  has no password field at all — it never touches other applications,
  browsers, or system-wide input.

This is meant purely to illustrate the concept of event logging in a UI
application (e.g. for an ethical-hacking / security-awareness lab) — not to
monitor other programs or other users.
"""

import os
import tkinter as tk
from datetime import datetime

OUTPUT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "keylog_output.txt")


class SimpleAppKeyLogger:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple In-App Key Logger (Demo Only)")
        self.logging_active = False

        info = tk.Label(
            root,
            text=(
                "Educational demo: keys are logged ONLY while typed in the box below,\n"
                "and ONLY while logging is running. Nothing outside this window is captured."
            ),
            justify="left",
            fg="gray20",
            wraplength=420,
        )
        info.pack(padx=10, pady=(10, 5))

        self.text_box = tk.Text(root, height=12, width=50)
        self.text_box.pack(padx=10, pady=5)
        self.text_box.bind("<Key>", self.on_key_press)

        button_frame = tk.Frame(root)
        button_frame.pack(pady=(0, 10))

        self.start_button = tk.Button(button_frame, text="Start", width=10, command=self.start_logging)
        self.start_button.grid(row=0, column=0, padx=5)

        self.stop_button = tk.Button(
            button_frame, text="Stop", width=10, command=self.stop_logging, state="disabled"
        )
        self.stop_button.grid(row=0, column=1, padx=5)

        self.status_label = tk.Label(root, text="Status: Stopped", fg="red")
        self.status_label.pack(pady=(0, 10))

    def start_logging(self):
        self.logging_active = True
        self.start_button.config(state="disabled")
        self.stop_button.config(state="normal")
        self.status_label.config(text="Status: Logging...", fg="green")
        with open(OUTPUT_FILE, "a", encoding="utf-8") as f:
            f.write(f"\n--- Session started {datetime.now().isoformat(timespec='seconds')} ---\n")

    def stop_logging(self):
        self.logging_active = False
        self.start_button.config(state="normal")
        self.stop_button.config(state="disabled")
        self.status_label.config(text="Status: Stopped", fg="red")
        with open(OUTPUT_FILE, "a", encoding="utf-8") as f:
            f.write(f"\n--- Session stopped {datetime.now().isoformat(timespec='seconds')} ---\n")

    def on_key_press(self, event):
        if not self.logging_active:
            return

        # Represent the key in a readable way (handles special keys too)
        key_repr = event.char if event.char and event.char.isprintable() else f"[{event.keysym}]"

        with open(OUTPUT_FILE, "a", encoding="utf-8") as f:
            f.write(key_repr)


def main():
    root = tk.Tk()
    app = SimpleAppKeyLogger(root)
    root.mainloop()


if __name__ == "__main__":
    main()
