import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import PIL

# -------- FUNCIONES --------
def calcular_edad(dia, mes, anio):
    hoy = datetime.now()
    edad = hoy.year - anio
    if (mes, dia) > (hoy.month, hoy.day):
        edad -= 1
    return edad

def signo_chino(anio):
    animales = [
        "Mono", "Gallo", "Perro", "Cerdo",
        "Rata", "Buey", "Tigre", "Conejo",
        "Dragón", "Serpiente", "Caballo", "Cabra"
    ]
    
    imagenes = [
        "mono.png", "gallo.png", "perro.png", "cerdo.png",
        "rata.png", "buey.png", "tigre.png", "conejo.png",
        "dragon.png", "serpiente.png", "caballo.png", "cabra.png"
    ]

    indice = anio % 12
    return animales[indice], imagenes[indice]

def imprimir():
    try:
        nombre = entrada_nombre.get()
        dia = int(entrada_dia.get())
        mes = int(entrada_mes.get())
        anio = int(entrada_anio.get())
        sexo = opcion_sexo.get()

        edad = calcular_edad(dia, mes, anio)
        signo, imagen = signo_chino(anio)

        resultado.config(
            text=f"Nombre: {nombre}\nEdad: {edad}\nSexo: {sexo}\nSigno chino: {signo}"
        )

        # Mostrar imagen
        img = Image.open(imagen)
        img = img.resize((100, 100))
        img = PIL.ImageTk.PhotoImage(img)

        etiqueta_imagen.config(image=img)
        etiqueta_imagen, Image = img

    except:
        messagebox.showerror("Error", "Verifica los datos")

# -------- VENTANA --------
ventana = tk.Tk()
ventana.title("Zodiaco Chino")

# -------- ENTRADAS --------
tk.Label(ventana, text="Nombre").grid(row=0, column=0)
entrada_nombre = tk.Entry(ventana)
entrada_nombre.grid(row=0, column=1)

tk.Label(ventana, text="Día").grid(row=1, column=0)
entrada_dia = tk.Entry(ventana)
entrada_dia.grid(row=1, column=1)

tk.Label(ventana, text="Mes").grid(row=2, column=0)
entrada_mes = tk.Entry(ventana)
entrada_mes.grid(row=2, column=1)

tk.Label(ventana, text="Año").grid(row=3, column=0)
entrada_anio = tk.Entry(ventana)
entrada_anio.grid(row=3, column=1)

# -------- RADIO BOTONES --------
opcion_sexo = tk.StringVar()
tk.Radiobutton(ventana, text="Masculino", variable=opcion_sexo, value="Masculino").grid(row=4, column=0)
tk.Radiobutton(ventana, text="Femenino", variable=opcion_sexo, value="Femenino").grid(row=4, column=1)

# -------- BOTÓN --------
tk.Button(ventana, text="Imprimir", command=imprimir).grid(row=5, column=0, columnspan=2)

# -------- RESULTADO --------
resultado = tk.Label(ventana, text="")
resultado.grid(row=6, column=0, columnspan=2)

# -------- IMAGEN --------
etiqueta_imagen = tk.Label(ventana)
etiqueta_imagen.grid(row=7, column=0, columnspan=2)

ventana.mainloop()
