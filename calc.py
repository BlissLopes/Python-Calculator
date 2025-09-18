import tkinter as tk

# --------- Basic Calculator Logic ---------
def add(x, y): return x + y
def subtract(x, y): return x - y
def multiply(x, y): return x * y
def divide(x, y):
    if y == 0:
        return "Error"
    return x / y

def calculate_expression(expr):
    try:
        # Very simple parser for two-number expressions like "5+3"
        for op in ['+', '-', '*', '/']:
            if op in expr:
                left, right = expr.split(op)
                left, right = float(left), float(right)
                if op == '+': return add(left, right)
                if op == '-': return subtract(left, right)
                if op == '*': return multiply(left, right)
                if op == '/': return divide(left, right)
        return expr
    except:
        return "Error"

# --------- Tkinter GUI ---------
def click(button_text):
    if button_text == "=":
        result = calculate_expression(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    elif button_text == "C":
        entry.delete(0, tk.END)
    else:
        entry.insert(tk.END, button_text)

root = tk.Tk()
root.title("Basic Calculator")

entry = tk.Entry(root, width=20, font=("Arial", 18), borderwidth=2, relief="solid", justify="right")
entry.grid(row=0, column=0, columnspan=4, padx=5, pady=5)

buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", ".", "=", "+",
    "C"
]

row, col = 1, 0
for btn in buttons:
    tk.Button(root, text=btn, width=5, height=2, font=("Arial", 14),
              command=lambda b=btn: click(b)).grid(row=row, column=col, padx=3, pady=3)
    col += 1
    if col > 3:
        col = 0
        row += 1

root.mainloop()
