import tkinter as tk

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List")
        self.root.geometry("360x460")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e1e")

        # Title
        title_label = tk.Label(
            self.root,
            text="TASKS",
            font=("Segoe UI", 16, "bold"),
            bg="#1e1e1e",
            fg="#ff9f0a"
        )
        title_label.pack(pady=(20, 10))

        # Input field + Add button
        input_frame = tk.Frame(self.root, bg="#1e1e1e")
        input_frame.pack(fill=tk.X, padx=20, pady=5)

        self.task_entry = tk.Entry(
            input_frame,
            font=("Segoe UI", 12),
            bg="#333333",
            fg="#ffffff",
            insertbackground="#ffffff",
            bd=0
        )
        self.task_entry.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, ipady=8, padx=(0, 8))
        self.task_entry.bind("<Return>", lambda event: self.add_task())

        add_btn = tk.Button(
            input_frame,
            text="Add",
            font=("Segoe UI", 11, "bold"),
            bg="#30d158",
            fg="#000000",
            width=7,
            bd=0,
            command=self.add_task
        )
        add_btn.pack(side=tk.RIGHT, ipady=6)

        # Task list box
        list_frame = tk.Frame(self.root, bg="#1e1e1e")
        list_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=15)

        self.task_listbox = tk.Listbox(
            list_frame,
            font=("Segoe UI", 12),
            bg="#2c2c2e",
            fg="#ffffff",
            selectbackground="#ff9f0a",
            selectforeground="#000000",
            bd=0,
            highlightthickness=0
        )
        self.task_listbox.pack(fill=tk.BOTH, expand=True)

        # Bottom action buttons
        btn_frame = tk.Frame(self.root, bg="#1e1e1e")
        btn_frame.pack(fill=tk.X, padx=20, pady=(0, 20))

        done_btn = tk.Button(
            btn_frame,
            text="Mark Done",
            font=("Segoe UI", 11, "bold"),
            bg="#ff9f0a",
            fg="#000000",
            bd=0,
            pady=8,
            command=self.mark_done
        )
        done_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 6))

        delete_btn = tk.Button(
            btn_frame,
            text="Delete",
            font=("Segoe UI", 11, "bold"),
            bg="#ff453a",
            fg="#ffffff",
            bd=0,
            pady=8,
            command=self.delete_task
        )
        delete_btn.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=(6, 0))

    def add_task(self):
        task = self.task_entry.get().strip()
        if task:
            self.task_listbox.insert(tk.END, f"• {task}")
            self.task_entry.delete(0, tk.END)

    def mark_done(self):
        selected = self.task_listbox.curselection()
        if selected:
            index = selected[0]
            text = self.task_listbox.get(index)
            if not text.startswith("✔ "):
                clean_text = text.lstrip("• ")
                self.task_listbox.delete(index)
                self.task_listbox.insert(index, f"✔ {clean_text}")

    def delete_task(self):
        selected = self.task_listbox.curselection()
        if selected:
            self.task_listbox.delete(selected[0])

if __name__ == "__main__":
    root = tk.Tk()
    TodoApp(root)
    root.mainloop()