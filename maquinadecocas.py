import tkinter as tk
from tkinter import messagebox, simpledialog
from tkinter import ttk

class MaquinaExpendedora:
    def __init__(self, root):
        self.root = root
        self.root.title("Máquina Expendedora")

        # Datos iniciales
        self.precio = 5
        self.dinero = 0

        self.productos = {
            "Coca": 8,
            "Fanta": 5,
            "Sprite": 5,
            "Agua": 4,
            "Jarrito": 5,
            "Mundet": 4
        }

        # MENU
        barra = tk.Menu(root)
        root.config(menu=barra)

        menu_surtir = tk.Menu(barra, tearoff=0)
        for prod in self.productos:
            menu_surtir.add_command(label=prod, command=lambda p=prod: self.surtir(p))

        barra.add_cascade(label="Surtir", menu=menu_surtir)
        barra.add_command(label="Cambiar Precio", command=self.cambiar_precio)

        # DINERO
        tk.Label(root, text="0.5, 1, 2, 5, 10").pack()
        self.entry = tk.Entry(root)
        self.entry.pack()

        tk.Button(root, text="Ingresar", command=self.ingresar_dinero).pack()

        self.lbl_dinero = tk.Label(root, text="Dinero: $ 0")
        self.lbl_dinero.pack()

        self.lbl_precio = tk.Label(root, text=f"Precio: $ {self.precio}")
        self.lbl_precio.pack()

        self.lbl_cambio = tk.Label(root, text="Cambio: $ 0")
        self.lbl_cambio.pack()

        # FRAME PRODUCTOS
        self.frame = tk.LabelFrame(root, text="Refrescos")
        self.frame.pack(padx=10, pady=10)

        self.opcion = tk.StringVar()

        self.botones = {}

        for prod in self.productos:
            rb = tk.Radiobutton(
                self.frame,
                text=f"{prod} ({self.productos[prod]})",
                variable=self.opcion,
                value=prod,
                state="disabled",
                command=self.seleccionar
            )
            rb.pack(anchor="w")
            self.botones[prod] = rb

        self.btn_tomar = tk.Button(root, text="Tomar Refresco",
                                   state="disabled",
                                   command=self.tomar_refresco)
        self.btn_tomar.pack()

    # FUNCIONES
    def ingresar_dinero(self):
        try:
            valor = float(self.entry.get())
            if valor not in [0.5, 1, 2, 5, 10]:
                raise ValueError

            self.dinero += valor
            self.lbl_dinero.config(text=f"Dinero: $ {self.dinero}")

            if self.dinero >= self.precio:
                self.habilitar_productos()

        except:
            messagebox.showerror("Error", "Moneda no válida")

        self.entry.delete(0, tk.END)

    def habilitar_productos(self):
        for prod, stock in self.productos.items():
            if stock > 0:
                self.botones[prod].config(state="normal")
        self.btn_tomar.config(state="normal")

    def seleccionar(self):
        pass  # Aquí podrías mostrar imagen si quieres

    def tomar_refresco(self):
        prod = self.opcion.get()

        if not prod:
            messagebox.showwarning("Aviso", "Selecciona un producto")
            return

        if self.productos[prod] <= 0:
            messagebox.showerror("Error", "Sin existencia")
            return

        # Descontar producto
        self.productos[prod] -= 1

        # Calcular cambio
        cambio = self.dinero - self.precio

        messagebox.showinfo("Compra exitosa",
                            f"Gracias por su compra\nCambio: $ {cambio}")

        self.lbl_cambio.config(text=f"Cambio: $ {cambio}")

        # Reset
        self.dinero = 0
        self.lbl_dinero.config(text="Dinero: $ 0")

        # Actualizar etiquetas
        for prod in self.productos:
            self.botones[prod].config(
                text=f"{prod} ({self.productos[prod]})"
            )

        # Deshabilitar si ya no hay
        self.deshabilitar()

    def deshabilitar(self):
        for prod in self.productos:
            if self.productos[prod] == 0:
                self.botones[prod].config(state="disabled")

        self.btn_tomar.config(state="disabled")
        self.opcion.set("")

    def surtir(self, prod):
        cantidad = simpledialog.askinteger("Surtir", f"Cantidad para {prod}")

        if cantidad is None or cantidad < 0:
            return

        self.productos[prod] += cantidad

        self.botones[prod].config(
            text=f"{prod} ({self.productos[prod]})"
        )

    def cambiar_precio(self):
        nuevo = simpledialog.askfloat("Precio", "Nuevo precio:")

        if nuevo is None or nuevo < 0:
            return

        self.precio = nuevo
        self.lbl_precio.config(text=f"Precio: $ {self.precio}")


# EJECUCIÓN
root = tk.Tk()
app = MaquinaExpendedora(root)
root.mainloop()