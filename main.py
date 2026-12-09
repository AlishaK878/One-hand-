import tkinter as tk
from tkinter import ttk, messagebox

ACTIONS = ["Open dashboard", "Create new item", "Save current work", "Search", "Show help"]
DEFAULTS = ["D", "N", "S", "F", "H"]

class App:
    def __init__(self, root):
        self.root = root
        root.title("One-Hand Shortcut Organizer")
        root.geometry("720x540")
        self.entries = {}
        ttk.Label(root, text="One-Hand Shortcut Organizer", font=("Segoe UI", 19, "bold")).pack(anchor="w", padx=20, pady=18)
        ttk.Label(root, text="Assign an easy single-key shortcut to each frequently used action.").pack(anchor="w", padx=20, pady=(0, 12))
        body = ttk.Frame(root, padding=16); body.pack(fill="both", expand=True)
        for action, default in zip(ACTIONS, DEFAULTS):
            card = ttk.LabelFrame(body, text=action, padding=12); card.pack(fill="x", pady=5)
            ttk.Label(card, text="Shortcut key").pack(side="left")
            entry = ttk.Entry(card, width=12, font=("Segoe UI", 12)); entry.pack(side="right")
            entry.insert(0, default); entry.bind("<KeyRelease>", lambda e: self.check())
            self.entries[action] = entry
        row = ttk.Frame(root, padding=16); row.pack(fill="x")
        ttk.Button(row, text="Check conflicts", command=self.check).pack(side="left")
        ttk.Button(row, text="Save assignments", command=self.save).pack(side="left", padx=8)
        ttk.Button(row, text="Reset defaults", command=self.reset).pack(side="left")
        self.status = tk.Label(root, text="No conflicts checked yet.", anchor="w", padx=20, pady=12)
        self.status.pack(fill="x")

    def check(self):
        seen, conflicts, invalid = {}, [], []
        for name, entry in self.entries.items():
            key = entry.get().strip().upper()
            if not key: continue
            valid = len(key) == 1 and key.isalnum()
            valid = valid or (key.startswith("F") and key[1:].isdigit() and 1 <= int(key[1:]) <= 12)
            if not valid: invalid.append(name)
            if key in seen: conflicts.append(f"{key}: {seen[key]} / {name}")
            else: seen[key] = name
        if conflicts:
            self.status.config(text="Conflict warning: " + "; ".join(conflicts), fg="#b42318")
        elif invalid:
            self.status.config(text="Invalid key in: " + ", ".join(invalid) + ". Use A-Z, 0-9 or F1-F12.", fg="#b54708")
        else:
            self.status.config(text="No conflicts found. Assignments are valid.", fg="#247044")
        return not conflicts and not invalid

    def save(self):
        if self.check():
            messagebox.showinfo("Saved", "\\n".join(f"{n}: {e.get().strip().upper()}" for n,e in self.entries.items()))

    def reset(self):
        for e, key in zip(self.entries.values(), DEFAULTS):
            e.delete(0, "end"); e.insert(0, key)
        self.check()

if __name__ == "__main__":
    root = tk.Tk(); App(root); root.mainloop()
