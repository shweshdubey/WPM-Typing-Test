import tkinter as tk
from tkinter import messagebox
import time
import random


# ─────────────────────────────────────────────
# SETTINGS
# ─────────────────────────────────────────────

BG_COLOR = "#0f1117"
TEXT_COLOR = "#ffffff"
CORRECT_COLOR = "#00ff88"
WRONG_COLOR = "#ff4d4d"
NOT_TYPED_COLOR = "#777777"
ACCENT_COLOR = "#00aaff"


# ─────────────────────────────────────────────
# LOAD RANDOM TEXT
# ─────────────────────────────────────────────

def load_text():
    with open("text.txt", "r") as f:
        lines = f.readlines()

    return random.choice(lines).strip()


# ─────────────────────────────────────────────
# MAIN APP
# ─────────────────────────────────────────────

class TypingTest:

    def __init__(self, root):

        self.root = root
        self.root.title("Speed Typing Test")
        self.root.geometry("1000x550")
        self.root.configure(bg=BG_COLOR)

        self.target_text = ""
        self.current_text = ""
        self.start_time = None
        self.test_running = False

        self.create_gui()
        self.start_test()


    # ─────────────────────────────────────────
    # GUI
    # ─────────────────────────────────────────

    def create_gui(self):

        # Title
        self.title_label = tk.Label(
            self.root,
            text="SPEED TYPING TEST",
            font=("Arial", 28, "bold"),
            fg=ACCENT_COLOR,
            bg=BG_COLOR
        )

        self.title_label.pack(pady=(30, 10))


        # Subtitle
        self.subtitle_label = tk.Label(
            self.root,
            text="Type the text as fast and accurately as possible",
            font=("Arial", 12),
            fg="#aaaaaa",
            bg=BG_COLOR
        )

        self.subtitle_label.pack(pady=(0, 25))


        # Typing text area
        self.text_label = tk.Label(
            self.root,
            text="",
            font=("Consolas", 18),
            bg=BG_COLOR,
            fg=NOT_TYPED_COLOR,
            wraplength=900,
            justify="left"
        )

        self.text_label.pack(
            padx=50,
            pady=30
        )


        # Hidden input field
        self.input_box = tk.Entry(
            self.root,
            font=("Arial", 1),
            bg=BG_COLOR,
            fg=BG_COLOR,
            insertbackground=BG_COLOR,
            borderwidth=0
        )

        self.input_box.place(
            x=-100,
            y=-100
        )


        # Statistics frame
        stats_frame = tk.Frame(
            self.root,
            bg=BG_COLOR
        )

        stats_frame.pack(pady=20)


        # WPM
        self.wpm_label = tk.Label(
            stats_frame,
            text="WPM: 0",
            font=("Arial", 18, "bold"),
            fg=CORRECT_COLOR,
            bg=BG_COLOR
        )

        self.wpm_label.pack(
            side="left",
            padx=30
        )


        # Accuracy
        self.accuracy_label = tk.Label(
            stats_frame,
            text="Accuracy: 0%",
            font=("Arial", 18, "bold"),
            fg=ACCENT_COLOR,
            bg=BG_COLOR
        )

        self.accuracy_label.pack(
            side="left",
            padx=30
        )


        # Buttons frame
        button_frame = tk.Frame(
            self.root,
            bg=BG_COLOR
        )

        button_frame.pack(pady=20)


        # Restart button
        self.restart_button = tk.Button(
            button_frame,
            text="Restart",
            font=("Arial", 12, "bold"),
            bg=ACCENT_COLOR,
            fg="white",
            activebackground="#0088cc",
            activeforeground="white",
            relief="flat",
            padx=25,
            pady=10,
            command=self.start_test
        )

        self.restart_button.pack(
            side="left",
            padx=10
        )


        # Exit button
        self.exit_button = tk.Button(
            button_frame,
            text="Exit",
            font=("Arial", 12, "bold"),
            bg="#333333",
            fg="white",
            activebackground="#444444",
            activeforeground="white",
            relief="flat",
            padx=25,
            pady=10,
            command=self.root.destroy
        )

        self.exit_button.pack(
            side="left",
            padx=10
        )


        # Keyboard binding
        self.root.bind(
            "<Key>",
            self.handle_key
        )


    # ─────────────────────────────────────────
    # START TEST
    # ─────────────────────────────────────────

    def start_test(self):

        self.target_text = load_text()

        self.current_text = ""

        self.start_time = None

        self.test_running = True

        self.wpm_label.config(
            text="WPM: 0"
        )

        self.accuracy_label.config(
            text="Accuracy: 0%"
        )

        self.update_display()

        self.root.focus_force()


    # ─────────────────────────────────────────
    # HANDLE KEYBOARD INPUT
    # ─────────────────────────────────────────

    def handle_key(self, event):

        if not self.test_running:
            return


        # Start timer when first key is pressed
        if self.start_time is None:
            self.start_time = time.time()


        # Backspace
        if event.keysym == "BackSpace":

            if self.current_text:
                self.current_text = self.current_text[:-1]


        # Ignore special keys
        elif len(event.char) == 1:

            if len(self.current_text) < len(self.target_text):

                self.current_text += event.char


        # Update screen
        self.update_display()


        # Check if test is complete
        if self.current_text == self.target_text:

            self.finish_test()

            return


        # Continue updating WPM
        self.update_stats()


    # ─────────────────────────────────────────
    # DISPLAY TEXT
    # ─────────────────────────────────────────

    def update_display(self):

        # Delete old text
        for widget in self.text_label.winfo_children():
            widget.destroy()


        # Create a frame for characters
        frame = tk.Frame(
            self.text_label,
            bg=BG_COLOR
        )

        frame.pack()


        for i, char in enumerate(self.target_text):

            # Character has not been typed
            if i >= len(self.current_text):

                color = NOT_TYPED_COLOR

            # Character is correct
            elif self.current_text[i] == char:

                color = CORRECT_COLOR

            # Character is wrong
            else:

                color = WRONG_COLOR


            # Current character
            if i == len(self.current_text):

                label = tk.Label(
                    frame,
                    text=char,
                    font=("Consolas", 18, "underline"),
                    fg=NOT_TYPED_COLOR,
                    bg=BG_COLOR
                )

            else:

                label = tk.Label(
                    frame,
                    text=char,
                    font=("Consolas", 18),
                    fg=color,
                    bg=BG_COLOR
                )


            label.pack(
                side="left"
            )


    # ─────────────────────────────────────────
    # CALCULATE STATISTICS
    # ─────────────────────────────────────────

    def update_stats(self):

        if self.start_time is None:
            return


        elapsed = max(
            time.time() - self.start_time,
            1
        )


        # WPM formula
        wpm = round(
            (len(self.current_text) / 5)
            / (elapsed / 60)
        )


        # Correct characters
        correct = sum(
            1
            for i, char in enumerate(self.current_text)
            if i < len(self.target_text)
            and char == self.target_text[i]
        )


        # Accuracy
        accuracy = round(
            (correct / len(self.current_text)) * 100
        ) if self.current_text else 0


        self.wpm_label.config(
            text=f"WPM: {wpm}"
        )

        self.accuracy_label.config(
            text=f"Accuracy: {accuracy}%"
        )


        # Keep updating WPM every 100ms
        self.root.after(
            100,
            self.update_stats
        )


    # ─────────────────────────────────────────
    # FINISH TEST
    # ─────────────────────────────────────────

    def finish_test(self):

        self.test_running = False

        elapsed = max(
            time.time() - self.start_time,
            1
        )


        # Final WPM
        wpm = round(
            (len(self.current_text) / 5)
            / (elapsed / 60)
        )


        # Correct characters
        correct = sum(
            1
            for i, char in enumerate(self.current_text)
            if i < len(self.target_text)
            and char == self.target_text[i]
        )


        # Final accuracy
        accuracy = round(
            (correct / len(self.current_text)) * 100
        )


        self.wpm_label.config(
            text=f"WPM: {wpm}"
        )

        self.accuracy_label.config(
            text=f"Accuracy: {accuracy}%"
        )


        messagebox.showinfo(
            "Test Complete",
            f"Typing Test Complete!\n\n"
            f"WPM: {wpm}\n"
            f"Accuracy: {accuracy}%"
        )


# ─────────────────────────────────────────────
# RUN APPLICATION
# ─────────────────────────────────────────────

root = tk.Tk()

app = TypingTest(root)

root.mainloop()
