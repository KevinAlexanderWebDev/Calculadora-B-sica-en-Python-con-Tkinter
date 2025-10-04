#Calculadora básica
"""El siguiente es un código para la creación de una calculadora básica usando el módulo tkinder para
vista de usuario, empleando un orden y estructura correctos, listo para ... copiar y pegar😉"""
import tkinter as tk
from tkinter import messagebox

# Funciones de operación
def operar(op):
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        resultado = {
            '+': num1 + num2,
            '-': num1 - num2,
            '*': num1 * num2,
            '/': num1 / num2 if num2 != 0 else 'Error: División por cero'
        }[op]
        label_result.config(text=f"Resultado: {resultado}")
    except ValueError:
        messagebox.showerror("Error", "Por favor ingresa números válidos.")

# Configuración de ventana
root = tk.Tk()
root.title("Calculadora Básica")
root.geometry("300x250")
root.configure(bg="#f0f0f0")

# Entradas
tk.Label(root, text="Número 1:", bg="#f0f0f0").pack(pady=5)
entry1 = tk.Entry(root)
entry1.pack()

tk.Label(root, text="Número 2:", bg="#f0f0f0").pack(pady=5)
entry2 = tk.Entry(root)
entry2.pack()

# Botones de operación
frame_buttons = tk.Frame(root, bg="#f0f0f0")
frame_buttons.pack(pady=10)

for symbol in ['+', '-', '*', '/']:
    tk.Button(frame_buttons, text=symbol, width=5, command=lambda s=symbol: operar(s)).pack(side=tk.LEFT, padx=5)

# Resultado
label_result = tk.Label(root, text="Resultado: ", bg="#f0f0f0", font=("Arial", 12))
label_result.pack(pady=10)

# Ejecutar
root.mainloop()
