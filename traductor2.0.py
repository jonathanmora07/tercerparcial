import tkinter as TK 
from tkinter import messagebox

# cargar palabras desde archivo
def cargar_diccionario(): 
    dic = {}
    try: 
        with open("diccionario.txt", "r") as f: 
            for linea in f: 
                esp, ing = linea.strip().split(",") 
                dicc[esp.lower()] = ing.lower() 
    except: 
        pass
    return dic

# guardar nueva plabra 
def guardar_palabra(esp, ing):
    with open("diccionario.text", "a") as f: f.write(f"{esp}, {ing}\n")


# traducir 
def traducir(): 
    palabra = entrada.get().lower()
    dic = cargar_diccionario() 
    
    if opcion.get() == 1: #Español -> ingles 
        resultado = dic.get(palabra, "No encontrada")
    else: # ingles -> Español 
        inv_dic = {v: k for k, v in dic.items()}
        resultado = inv_dic.get(palabra, "No encontrada") 
        
    IbI_resultado.confi(text=resultado) 
    
    # agregar nueva palabra 
    def agregar(): 
        esp = entrada_esp.get().lower()
        ing = entrada_ing.get().lower() 
        
        if esp =="" or ing == "": 
            messagebox.showerror("Error", "campo vacios")
            return 
        
        guardar_palabra(esp, ing)
        messagebox.showinfo("Exito", "Palabra agregada")
        
# ===========================
#  TNTEREA7
# ===========================

root = tk.TK() 
root.title("Traductor")
root.geometry("350x350")

# entrada
entrada = tk.Entry(root)
entrada.pack(pady=10) 

# opcion idioma
opcion = tk.IntVar()
opcion.set(1) 

tk.Radiobutton(root, text="Español -> ingles", variable=opcion, value=1).pack()
tk.Radioutton(root, text="Ingles -> Español", variable=opcion, value=2).pack()

# boton traducir 
tk.Button(root, text="Traducir", command=traducir).pack(pady=10) 

# resultado 
IbI_resultado = tk.label(root, text="")
IbI_resultado.pack(pady=10) 

# seccion agregar
tk.Label(root, text="Agregar nueva palabra").pack()

entrada_esp = tk.Entry(root)
entrada_esp.pack() 
entrada_esp.insert(0, "Español")

entrada_ing = tk.Entry(root)
entrada_ing.pack()
entrada_ing.insert(0, "Ingles") 

tk.Button(root, text="Agregar", command=agregar).pack(pady=10)

root.mainloop() 