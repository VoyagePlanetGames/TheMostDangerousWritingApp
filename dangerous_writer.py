"""
Day 90 — The Most Dangerous Writing App (desktop edition)
---------------------------------------------------------
Type continuously. If you stop for more than IDLE_LIMIT seconds,
every word you've written is wiped. No saves. No mercy.

Run:  python dangerous_writer.py
"""

import tkinter as tk
from tkinter import ttk, messagebox

IDLE_LIMIT = 5          # seconds before the wipe
TICK_MS    = 100        # how often we poll the clock
WORD_GOAL  = 250        # session word target (change to taste)

BG_CALM    = "#1e1e2e"
BG_PANIC   = "#5b1d1d"
FG_TEXT    = "#f5f5f5"
ACCENT     = "#f38ba8"


class DangerousWriter(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("The Most Dangerous Writing App — D90")
        self.geometry("900x600")
        self.configure(bg=BG_CALM)

        self.last_keystroke = self.tk.call("clock", "milliseconds")
        self.running = False
        self.finished = False

        self._build_ui()
        self._tick()

    # ---------- UI ----------
    def _build_ui(self):
        header = tk.Frame(self, bg=BG_CALM)
        header.pack(fill="x", padx=20, pady=(16, 8))

        self.status = tk.Label(
            header,
            text="Start typing to begin. Stop for 5s → everything dies.",
            font=("Helvetica", 13, "bold"),
            bg=BG_CALM, fg=FG_TEXT,
        )
        self.status.pack(side="left")

        self.word_count = tk.Label(
            header, text="0 / {} words".format(WORD_GOAL),
            font=("Helvetica", 12), bg=BG_CALM, fg=ACCENT,
        )
        self.word_count.pack(side="right")

        # Progress bar = the doom clock
        style = ttk.Style(self)
        style.theme_use("default")
        style.configure("Doom.Horizontal.TProgressbar",
                        troughcolor=BG_CALM, background=ACCENT,
                        bordercolor=BG_CALM, lightcolor=ACCENT, darkcolor=ACCENT)
        self.timer_bar = ttk.Progressbar(
            self, style="Doom.Horizontal.TProgressbar",
            maximum=IDLE_LIMIT * 1000, value=0,
        )
        self.timer_bar.pack(fill="x", padx=20, pady=(0, 12))

        self.text = tk.Text(
            self, wrap="word",
            font=("Georgia", 16), bg=BG_CALM, fg=FG_TEXT,
            insertbackground=FG_TEXT, relief="flat",
            padx=24, pady=24, undo=False,
        )
        self.text.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        self.text.focus_set()
        self.text.bind("<Key>", self._on_key)

    # ---------- core loop ----------
    def _on_key(self, _event):
        if self.finished:
            return
        self.running = True
        self.last_keystroke = self.tk.call("clock", "milliseconds")
        self._update_word_count()

    def _tick(self):
        if self.running and not self.finished:
            now = self.tk.call("clock", "milliseconds")
            idle_ms = now - self.last_keystroke
            self.timer_bar["value"] = min(idle_ms, IDLE_LIMIT * 1000)

            # Panic glow as we approach the wipe
            if idle_ms > IDLE_LIMIT * 1000 * 0.6:
                self.configure(bg=BG_PANIC)
                self.text.configure(bg=BG_PANIC)
            else:
                self.configure(bg=BG_CALM)
                self.text.configure(bg=BG_CALM)

            if idle_ms >= IDLE_LIMIT * 1000:
                self._wipe()

            self._check_goal()

        self.after(TICK_MS, self._tick)

    def _wipe(self):
        self.text.delete("1.0", "end")
        self.running = False
        self.timer_bar["value"] = 0
        self.configure(bg=BG_CALM)
        self.text.configure(bg=BG_CALM)
        self.status.config(text="💀 Wiped. Start over.", fg=ACCENT)

    def _update_word_count(self):
        text = self.text.get("1.0", "end-1c")
        words = len(text.split())
        self.word_count.config(text=f"{words} / {WORD_GOAL} words")

    def _check_goal(self):
        text = self.text.get("1.0", "end-1c")
        if len(text.split()) >= WORD_GOAL and not self.finished:
            self.finished = True
            self.running = False
            self.status.config(text="🏆 You survived. Saved as session.txt", fg="#a6e3a1")
            with open("session.txt", "w", encoding="utf-8") as f:
                f.write(text)
            messagebox.showinfo(
                "You survived",
                f"You hit {WORD_GOAL} words. Output saved to session.txt.",
            )


if __name__ == "__main__":
    DangerousWriter().mainloop()
