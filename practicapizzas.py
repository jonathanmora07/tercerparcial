import customtkinter as ctk
from tkinter import ttk, messagebox
import os

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

archivo_temp = "pedido.txt"
archivo_ventas = "ventas.txt"

# Precios base
precios = {
    "Chica": 80,
    "Mediana": 120,
    "Grande": 160
}

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Pizzería Mora")
        self.geometry("900x600")

        self.crear_widgets()

    def crear_widgets(self):

        # ================= CLIENTE =================
        frame_cliente = ctk.CTkFrame(self)
        frame_cliente.pack(pady=10, padx=10, fill="x")

        ctk.CTkLabel(frame_cliente, text="Nombre").grid(row=0, column=0, padx=5)
        self.nombre = ctk.CTkEntry(frame_cliente)
        self.nombre.grid(row=0, column=1)

        ctk.CTkLabel(frame_cliente, text="Dirección").grid(row=0, column=2)
        self.direccion = ctk.CTkEntry(frame_cliente)
        self.direccion.grid(row=0, column=3)

        ctk.CTkLabel(frame_cliente, text="Teléfono").grid(row=1, column=0)
        self.telefono = ctk.CTkEntry(frame_cliente)
        self.telefono.grid(row=1, column=1)

        ctk.CTkLabel(frame_cliente, text="Fecha").grid(row=1, column=2)
        self.fecha = ctk.CTkEntry(frame_cliente, placeholder_text="dd-mm-aaaa")
        self.fecha.grid(row=1, column=3)

        # ================= PIZZA =================
        frame_pizza = ctk.CTkFrame(self)
        frame_pizza.pack(pady=10, padx=10, fill="x")

        ctk.CTkLabel(frame_pizza, text="Tamaño").grid(row=0, column=0)
        self.tamano = ctk.CTkComboBox(frame_pizza, values=["Chica", "Mediana", "Grande"])
        self.tamano.grid(row=0, column=1)

        ctk.CTkLabel(frame_pizza, text="Ingredientes").grid(row=0, column=2)
        self.ingredientes = ctk.CTkEntry(frame_pizza)
        self.ingredientes.grid(row=0, column=3)

        ctk.CTkLabel(frame_pizza, text="Cantidad").grid(row=0, column=4)
        self.cantidad = ctk.CTkEntry(frame_pizza, width=80)
        self.cantidad.grid(row=0, column=5)

        # ================= BOTONES =================
        ctk.CTkButton(frame_pizza, text="Agregar", command=self.agregar).grid(row=1, column=1, pady=10)
        ctk.CTkButton(frame_pizza, text="Quitar", command=self.quitar).grid(row=1, column=2)
        ctk.CTkButton(frame_pizza, text="Terminar", command=self.terminar).grid(row=1, column=3)

        # ================= TABLA =================
        columnas = ("Tamaño", "Ingredientes", "Cantidad", "Subtotal")

        self.tree = ttk.Treeview(self, columns=columnas, show="headings")
        for col in columnas:
            self.tree.heading(col, text=col)

        self.tree.pack(pady=10, fill="both", expand=True)

        # ================= TOTAL =================
        self.label_total = ctk.CTkLabel(self, text="Total: $0")
        self.label_total.pack(pady=10)

    # ================= FUNCIONES =================

    def agregar(self):
        tam = self.tamano.get()
        ing = self.ingredientes.get()
        try:
            cant = int(self.cantidad.get())
        except:
            messagebox.showerror("Error", "Cantidad inválida")
            return

        precio = precios[tam]
        subtotal = precio * cant

        self.tree.insert("", "end", values=(tam, ing, cant, subtotal))

        # Guardar en archivo
        with open(archivo_temp, "a") as f:
            f.write(f"{tam},{ing},{cant},{subtotal}\n")

        self.ingredientes.delete(0, "end")
        self.cantidad.delete(0, "end")

    def quitar(self):
        selected = self.tree.selection()
        if not selected:
            return

        self.tree.delete(selected)

        # Reescribir archivo
        with open(archivo_temp, "w") as f:
            for item in self.tree.get_children():
                valores = self.tree.item(item, "values")
                f.write(",".join(map(str, valores)) + "\n")

    def terminar(self):
        total = 0

        if not os.path.exists(archivo_temp):
            return

        with open(archivo_temp, "r") as f:
            for linea in f:
                datos = linea.strip().split(",")
                total += float(datos[3])

        self.label_total.configure(text=f"Total: ${total}")

        # Guardar venta acumulada
        with open(archivo_ventas, "a") as f:
            f.write(f"{self.nombre.get()} - ${total}\n")

        messagebox.showinfo("Compra", f"Total a pagar: ${total}")

        # Limpiar
        os.remove(archivo_temp)
        for item in self.tree.get_children():
            self.tree.delete(item)


if __name__ == "__main__":
    app = App()
    app.mainloop()