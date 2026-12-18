import tkinter as tk
from tkinter import ttk

import calc

# Which function each operator button calls
OPERATIONS = {
    "+": calc.add,
    "−": calc.subtract,
    "×": calc.multiply,
    "÷": calc.divide,
    "xʸ": calc.power,
}

# The keypad, row by row: (label, how many columns the button is wide).
# An empty label "" leaves a free place for a future button.
LAYOUT = [
    [("C", 1), ("√", 1), ("xʸ", 1), ("÷", 1)],
    [("7", 1), ("8", 1), ("9", 1), ("×", 1)],
    [("4", 1), ("5", 1), ("6", 1), ("−", 1)],
    [("1", 1), ("2", 1), ("3", 1), ("+", 1)],
    [("0", 2), (".", 1), ("=", 1)],
]

# What the calculator remembers between button presses
state = {"first": None, "operation": None, "new_number": True}


def show(number):
    display.set(f"{number:.10g}")


def press(key):
    if key in "0123456789.":
        type_digit(key)
    elif key == "C":
        clear()
    elif key == "=":
        equals()
    elif key == "√":
        square_root()
    else:
        choose_operation(key)


def type_digit(key):
    if state["new_number"]:
        display.set("")
        state["new_number"] = False
    if key == "." and "." in display.get():
        return
    display.set(display.get() + key)


def choose_operation(symbol):
    if display.get() == "Error":
        return
    if state["operation"] and not state["new_number"]:
        equals()  # 2 + 3 + … shows 5 straight away
    state["first"] = float(display.get())
    state["operation"] = OPERATIONS[symbol]
    state["new_number"] = True


def equals():
    if state["operation"] is None:
        return
    try:
        result = state["operation"](state["first"], float(display.get()))
        show(result)
    except ZeroDivisionError:
        display.set("Error")
    state["operation"] = None
    state["new_number"] = True


def square_root():
    try:
        show(calc.sqrt(float(display.get())))
    except ValueError:
        display.set("Error")
    state["new_number"] = True


def clear():
    display.set("0")
    state.update(first=None, operation=None, new_number=True)


def button_style(key):
    if key in OPERATIONS or key == "=":
        return "Operator.TButton"
    if key in "0123456789.":
        return "Digit.TButton"
    return "Function.TButton"


# --- the window ---
root = tk.Tk()
root.title("Workshop Calculator 1.0")
root.configure(bg="#1C1C1E", padx=12, pady=12)
root.resizable(False, False)

style = ttk.Style()
style.theme_use("clam")  # a theme that allows button colours on every OS
for name, colour, pressed in [
    ("Digit.TButton", "#3A3A3C", "#5A5A5E"),
    ("Function.TButton", "#636366", "#8E8E93"),
    ("Operator.TButton", "#FF9F0A", "#FFB340"),
]:
    style.configure(name, font=("Arial", 22), foreground="#FFFFFF",
                    background=colour, borderwidth=0, padding=(0, 18), width=4)
    style.map(name, background=[("active", pressed)])

display = tk.StringVar(value="0")
tk.Label(root, textvariable=display, anchor="e", font=("Arial", 40),
         bg="#1C1C1E", fg="#FFFFFF", padx=8, pady=12).grid(
    row=0, column=0, columnspan=4, sticky="ew")

for row, keys in enumerate(LAYOUT, start=1):
    column = 0
    for key, width in keys:
        if not key:  # free place: no button yet
            column += width
            continue
        button = ttk.Button(root, text=key, style=button_style(key),
                            command=lambda k=key: press(k))
        button.grid(row=row, column=column, columnspan=width,
                    sticky="nsew", padx=3, pady=3)
        column += width

root.mainloop()
