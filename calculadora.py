import tkinter as tk
from tkinter import messagebox

def button_press(value):
    """

     
    """
    current_text = entrada.get()
    
    if value == "C":
        entrada.delete(0, tk.END)
    elif value == "=":
        try:
            result = eval(current_text)
            entrada.delete(0, tk.END)
            entrada.insert(0, str(result))
        except (SyntaxError, ZeroDivisionError, ValueError):
            messagebox.showerror("Error", "Expresión inválida")
            entrada.delete(0, tk.END)
    else:
        entrada.insert(tk.END, value)

ventana = tk.Tk()
ventana.title("Calculadora")
ventana.geometry("400x440")
ventana.resizable(False, False)

entrada = tk.Entry(ventana, width=25, font=("Arial", 20), justify="right")
entrada.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', '=', '+'
]

row = 1
col = 0
for button in buttons:
    tk.Button(ventana, text=button, width=5, height=2, font=("Arial", 16),
              command=lambda b=button: button_press(b)).grid(row=row, column=col, padx=5, pady=5)
    col += 1
    if col > 3:
        col = 0
        row += 1

tk.Button(ventana, text="C", width=5, height=2, font=("Arial", 16),
          command=lambda: button_press('C')).grid(row=row, column=0, columnspan=2, padx=5, pady=5)

ventana.mainloop()