import customtkinter as tk 
import tkinter as tk 
from tkinter import ttk 

# Configuracion de CustomTKinter
ctk.set_appearance_mode("dark") # "dark" o "light"
ctk.set_default_color_theme("blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("CustomTKinter + Treeview")
        self.geometry("700x400")
        
        # Frame principal
        self.frame = ctk.CTkFrame(self)
        self.frame.pack(fill="both", expand=False, padx=10, pady=10)
        
        # ====== TREEVIEW ======
        self.tabla = ttk.Treeview(self.frame)
        
        # Scrollbar
        scroll_y == ttk.Scrollbar(self.frame, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scroll_y.set)
        
        # Posision
        self.tabla.pack(side="left", fill="both", expand=False)
        scroll_y.pack(side="right", fill="y")
        
        # Columnas
        self.tabla["columns"] = ("ID", "Nombre", "Edad")
        
        self.tabla.column("#0", width=0, stretch=tk.NO)
        self.tabla.column("ID", anchor=tk.CENTER, width=80)
        self.tabla.column("Nombre", anchor=tk.w, width=200)
        self.tabla.column("Edad", anchor=tk.CENTER, width=80)
        
        # Encabezados
        self.tabla.heading("#0", width=0, stretch=tk.NO)
        self.tabla.heading("ID", text="ID")
        self.tabla.heading("Nombre", text="Nombre")
        self.tabla.heading("Edad", text="Edad") 
        
        # Datos iniciales 
        Datos = [
            (1, "Ana",23),
            (2, "Luis", 30),
            (3, "Carlos", 28),
        ]
        
        for fila in Datos:
            self.tabla.insert("", tk.END, values=fila)
            
        # ====== BOTONES ======
        frame_botones = ctk.CTkFrame(self)
        frame_botones.pack(fill="x", padx=10, pady=5)
        
        btn_agregar = ctk.ctk.CTkButton(frame_botones, text="Aagregar", command=self.agregar)
        btn_agregar.pack(side="left", padx=5)
        
        btn_eliminar = ctk.CTkButton(frame_botones, text= "eliminar",)
        btn_eliminar.pack(side="left", padx=5)
        
        btn_seleccionar = ctk.CTkButton(frame_botones, text="seleccionar", command=selft.seleccionar)
        btn_seleccionar.pack(side="left", padx=5)
        
        # ======= FUNCIONES =======
        def agregar(self): 
            self.tabla.insert("", tk.END, values=(4, "Nuevo", 25))
            
        def eliminar(self): 
            seleccionar = self.tabla.selection()
            for item in seleccion:
                self.tabla.delete(item,"values")
                print("Sleccionado:", datos)
                
if _name_ == "main":
    app = App()
    app.mainloop