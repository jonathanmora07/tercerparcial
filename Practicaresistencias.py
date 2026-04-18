import tkinter as tk
from tkinter import ttk

# Diccionario de valores
valores = {
    "Negro": (0, 1),
    "Café": (1, 10),
    "Rojo": (2, 100),
    "Naranja": (3, 1000),
    "Amarillo": (4, 10000),
    "Verde": (5, 100000),
    "Azul": (6, 1000000),
    "Violeta": (7, 10000000),
    "Gris": (8, 100000000),
    "Blanco": (9, 1000000000)
}

# Función para calcular
def calcular():
    c1 = combo1.get()
    c2 = combo2.get()
    c3 = combo3.get()
    tol = tolerancia.get()

    if c1 and c2 and c3:
        v1 = valores[c1][0]
        v2 = valores[c2][0]
        mult = valores[c3][1]

        valor = (v1 * 10 + v2) * mult

        if tol == "oro":
            porcentaje = 0.05
        else:
            porcentaje = 0.10

        maximo = valor * (1 + porcentaje)
        minimo = valor * (1 - porcentaje)

        lbl_valor.config(text=f"Valor ohm: {valor}")
        lbl_max.config(text=f"Valor máximo: {int(maximo)}")
        lbl_min.config(text=f"Valor mínimo: {int(minimo)}")

# Crear ventana
root = tk.Tk()
root.title("Calculadora de Resistencias")
root.geometry("350x500")
root.configure(bg="#9fd3e6")

# Título
titulo = tk.Label(root, text="Calcular Valor de resistencias",
                  bg="#b6ff00", font=("Arial", 12, "bold"))
titulo.pack(pady=10)

# Combobox
colores = list(valores.keys())

combo1 = ttk.Combobox(root, values=colores)
combo1.pack(pady=5)

combo2 = ttk.Combobox(root, values=colores)
combo2.pack(pady=5)

combo3 = ttk.Combobox(root, values=colores)
combo3.pack(pady=5)

# Tolerancia
tolerancia = tk.StringVar(value="oro")

tk.Label(root, text="Tolerancia", bg="#9fd3e6").pack()

tk.Radiobutton(root, text="Oro", variable=tolerancia, value="oro", bg="#9fd3e6").pack()
tk.Radiobutton(root, text="Plata", variable=tolerancia, value="plata", bg="#9fd3e6").pack()

# Botón calcular
btn = tk.Button(root, text="Calcular", bg="#b6ff00", command=calcular)
btn.pack(pady=15)

# Resultados
lbl_valor = tk.Label(root, text="Valor ohm:", bg="#9fd3e6")
lbl_valor.pack()

lbl_max = tk.Label(root, text="Valor máximo:", bg="#9fd3e6")
lbl_max.pack()

lbl_min = tk.Label(root, text="Valor mínimo:", bg="#9fd3e6")
lbl_min.pack()

root.mainloop()