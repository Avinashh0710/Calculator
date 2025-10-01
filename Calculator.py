import tkinter as tk

# Function to update the display
def update_display(value):
    current_text = display_var.get()
    display_var.set(current_text + value)

# Function to clear the display
def clear_display():
    display_var.set("")

# Function to delete the last character
def delete_last():
    current_text = display_var.get()
    display_var.set(current_text[:-1])

# Function to calculate the result
def calculate_result():
    try:
        result = eval(display_var.get())
        display_var.set(result)
    except Exception:
        display_var.set("Error")

root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")
root.config(bg="#1c1c1c")

# StringVar to store the display text
display_var = tk.StringVar()

# Create the display
display = tk.Entry(root, textvariable=display_var, font=('Arial', 18), bg="#1c1c1c", fg="white", bd=0, justify="right")
display.grid(row=0, column=0, columnspan=4, padx=10, pady=15)
display.config(highlightbackground="#dcdcdc", highlightthickness=2)

# Define button styles
button_style = {
    "font": ('Arial', 14),
    "bg": "#4d4d4d",
    "fg": "white",
    "activebackground": "#666666",
    "relief": "flat",
    "bd": 0,
    "highlightthickness": 0,
    "width": 4,
    "height": 2
}

function_button_style = {
    **button_style,
    "bg": "#ff7f50",
    "activebackground": "#ff6347"
}

equal_button_style = {
    **button_style,
    "bg": "#32cd32",
    "activebackground": "#2e8b57",
    "height": 2
}

# Create calculator buttons
buttons = [
    ('C', 1, 0, clear_display, function_button_style),
    ('DEL', 1, 1, delete_last, function_button_style),
    ('%', 1, 2, lambda: update_display('%'), function_button_style),
    ('/', 1, 3, lambda: update_display('/'), function_button_style),
    ('7', 2, 0, lambda: update_display('7'), button_style),
    ('8', 2, 1, lambda: update_display('8'), button_style),
    ('9', 2, 2, lambda: update_display('9'), button_style),
    ('', 2, 3, lambda: update_display(''), function_button_style),
    ('4', 3, 0, lambda: update_display('4'), button_style),
    ('5', 3, 1, lambda: update_display('5'), button_style),
    ('6', 3, 2, lambda: update_display('6'), button_style),
    ('-', 3, 3, lambda: update_display('-'), function_button_style),
    ('1', 4, 0, lambda: update_display('1'), button_style),
    ('2', 4, 1, lambda: update_display('2'), button_style),
    ('3', 4, 2, lambda: update_display('3'), button_style),
    ('+', 4, 3, lambda: update_display('+'), function_button_style),
    ('0', 5, 0, lambda: update_display('0'), button_style),
    ('.', 5, 1, lambda: update_display('.'), button_style),
    ('=', 5, 2, calculate_result, equal_button_style)
]

# Place the buttons on the grid
for (text, row, col, command, style) in buttons:
    button = tk.Button(root, text=text, command=command, **style)
    button.grid(row=row, column=col, padx=5, pady=5)

# Start the main event loop
root.mainloop()