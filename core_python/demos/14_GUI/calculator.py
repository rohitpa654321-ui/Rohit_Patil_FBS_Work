
import tkinter as tk

# Main window
root = tk.Tk()
root.title("Python Calculator")
root.geometry("320x430")
root.resizable(False, False)

# Display
display = tk.Entry(root,font=("Arial", 22),justify ="right",borderwidth = 5)
display.pack(fill="x", padx=10, pady=15, ipady=10)

# Button click function
def click(value):
    display.insert(tk.END, value)

# Clear function
def clear():
    display.delete(0, tk.END)

# Calculation function
def calculate():
    try:
        expression = display.get()
        result = eval(expression)
        display.delete(0, tk.END)
        display.insert(0, str(result))

    except ZeroDivisionError:
        display.delete(0, tk.END)
        display.insert(0, "Cannot divide by zero")

    except Exception:
        display.delete(0, tk.END)
        display.insert(0, "Invalid Expression")

# Button layout
buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"]
]

# Create button frame
frame = tk.Frame(root) 
frame.pack(expand=True, fill="both", padx=5, pady=5)

# Generate buttons
for r, row in enumerate(buttons):
    for c, value in enumerate(row):

        if value == "=":
            command = calculate
        else:
            command = lambda x=value: click(x)
 
        button = tk.Button(frame, text=value, font=("Arial", 18), command=command )

        button.grid( row=r, column=c, sticky="nswe", padx=3, pady=3 )

# Clear button
clear_button = tk.Button(root, text="CLEAR", font=("Arial", 15), command=clear )

clear_button.pack(fill="x", padx=10, pady=10)

# Equal button sizing
for i in range(4):
    frame.columnconfigure(i, weight=1)
    frame.rowconfigure(i, weight=1)

root.mainloop()
