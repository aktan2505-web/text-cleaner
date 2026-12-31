"""Simple graphical interface for Text Cleaner."""

import tkinter as tk
from tkinter import messagebox
from cleaner import clean_text


BG = "#111827"
PANEL = "#1f2937"
TEXT = "#f9fafb"
MUTED = "#9ca3af"
ACCENT = "#22c55e"


class TextCleanerApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Text Cleaner")
        self.root.geometry("820x620")
        self.root.minsize(600, 460)
        self.root.configure(bg=BG)

        header = tk.Frame(root, bg=BG)
        header.pack(fill="x", padx=24, pady=(22, 12))

        tk.Label(
            header, text="Text Cleaner", bg=BG, fg=TEXT,
            font=("Segoe UI", 22, "bold")
        ).pack(anchor="w")
        tk.Label(
            header, text="Clean up extra spaces and blank lines in seconds.",
            bg=BG, fg=MUTED, font=("Segoe UI", 10)
        ).pack(anchor="w", pady=(4, 0))

        editor = tk.Frame(root, bg=PANEL, padx=12, pady=12)
        editor.pack(fill="both", expand=True, padx=24, pady=8)

        self.text = tk.Text(
            editor, wrap="word", undo=True, bg=PANEL, fg=TEXT,
            insertbackground=TEXT, selectbackground="#374151",
            relief="flat", borderwidth=0, font=("Consolas", 11),
            padx=8, pady=8
        )
        scrollbar = tk.Scrollbar(editor, command=self.text.yview)
        self.text.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self.text.pack(side="left", fill="both", expand=True)
        self.text.bind("<<Modified>>", self.update_count)

        actions = tk.Frame(root, bg=BG)
        actions.pack(fill="x", padx=24, pady=(10, 4))

        self.make_button(actions, "Clean text", self.clean, ACCENT, "#052e16").pack(side="left")
        self.make_button(actions, "Copy", self.copy, "#374151", TEXT).pack(side="left", padx=8)
        self.make_button(actions, "Clear", self.clear, "#374151", TEXT).pack(side="left")

        self.count = tk.Label(
            root, text="0 characters", bg=BG, fg=MUTED,
            font=("Segoe UI", 9)
        )
        self.count.pack(anchor="e", padx=26, pady=(4, 16))

    @staticmethod
    def make_button(parent, label, command, background, foreground):
        return tk.Button(
            parent, text=label, command=command, bg=background,
            fg=foreground, activebackground=background,
            activeforeground=foreground, relief="flat",
            padx=16, pady=9, cursor="hand2",
            font=("Segoe UI", 10, "bold")
        )

    def update_count(self, _event=None):
        value = self.text.get("1.0", "end-1c")
        self.count.config(text=f"{len(value)} characters")
        self.text.edit_modified(False)

    def clean(self):
        original = self.text.get("1.0", "end-1c")
        result = clean_text(original)
        self.text.delete("1.0", "end")
        self.text.insert("1.0", result)
        self.update_count()

    def copy(self):
        value = self.text.get("1.0", "end-1c")
        if not value:
            messagebox.showinfo("Text Cleaner", "There is no text to copy.")
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(value)
        self.root.update()
        messagebox.showinfo("Text Cleaner", "Cleaned text copied to clipboard.")

    def clear(self):
        self.text.delete("1.0", "end")
        self.update_count()


def main() -> None:
    root = tk.Tk()
    TextCleanerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
