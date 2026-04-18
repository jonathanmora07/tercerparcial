import tkinter as tk 
from tkinter import messagebox 


def guardar_archivo(): 
    nombre = entrada_nombre.get()
    contenido = cuadro_texto.get("1.0 tk.END")
    
    try: 
        with open(nombre, "w") as archivo:
            archivo.write(contenido)
        messagebox.showinfo("Exito", "Archivo guardado correctamente")
    except: 
        messagebox.showerror("Error", "No se pudo guardar el archivo")
        
        
        def abrir_archivo():
            nombre = entrada_nombre.get()
            
            try:
                with open (nombre, "r") as archivo: 
                    contenido = archivo.read()
                    cuadro_text.delete("1.0", tk.END)
                    cuadro_text.insert(tk.END, contenido)
            except FileNotFoundError: 
                messagebox.showerror("Error", "El archivo no existe")
