import tkinter as tk

class Calculator:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Simple Calculator")
        self.root.geometry("300x400")
        self.root.resizable(False, False)
        self.root.configure(bg="#2e2e2e")

        self.current = "0"
        self.previous = ""
        self.operation = ""
        self.new_number = True

        self.create_display()
        self.create_buttons()
        self.update_display()  # Fix: show "0" at start

        self.root.mainloop()

    def create_display(self):
        self.display_var = tk.StringVar()
        self.display = tk.Label(
            self.root,
            textvariable=self.display_var,
            font=("Arial", 22),
            fg="white",
            anchor="e",
            padx=10,
            height=2
        )
        self.display.pack(fill="both")

    def create_buttons(self):
        buttons = [
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            ["0", ".", "=", "+"],
            ["C"]
        ]

        for row_values in buttons:
            row = tk.Frame(self.root, bg="#2e2e2e")
            row.pack(expand=True, fill="both")

            for value in row_values:
                btn = tk.Button(
                    row,
                    text=value,
                    font=("Arial", 16),
                    bg="#555555",
                    fg="white",
                    activebackground="#888888",
                    padx=20,
                    pady=20,
                    command=lambda v=value: self.on_click(v)
                )
                btn.pack(side="left", expand=True, fill="both")

    def on_click(self, value):
        if value in "0123456789.":
            self.append_number(value)
        elif value in "+-*/":
            self.set_operation(value)
        elif value == "=":
            self.calculate()
        elif value == "C":
            self.clear()

    def append_number(self, value):
        if self.new_number:
            self.current = "" if value != "." else "0"
            self.new_number = False

        if value == "." and "." in self.current:
            return  # prevent multiple decimals

        self.current += value
        self.update_display()

    def set_operation(self, op):
        if not self.new_number:
            self.calculate()
        self.previous = self.current
        self.operation = op
        self.new_number = True

    def calculate(self):
        try:
            if self.operation:
                expression = self.previous + self.operation + self.current
                result = str(eval(expression))
                self.current = result
                self.operation = ""
                self.previous = ""
        except Exception:
            self.current = "Error"
        self.update_display()
        self.new_number = True

    def clear(self):
        self.current = "0"
        self.previous = ""
        self.operation = ""
        self.new_number = True
        self.update_display()

    def update_display(self):
        self.display_var.set(self.current)


# Run the calculator
if __name__ == "__main__":
    Calculator()
