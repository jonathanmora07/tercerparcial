
'''
manejo de archivos de texto 
Apertura de archivos 
    open("archivo.txt","r")
    
Modos principales:

Modo Descripcion
r Leer 
w Escribir (sobrescribe)
a Agregar 
x Crear Archivo

***** Lectura de archivos
    * archivo.red()
    * archivo.readline()
    * archivo.readlines() 
    
***** Escritura de archivos
    * archivo.write("Texto a escribir")
    * archivo.writelines(["Linea 1\n", "Linea 2\n"])
    
    
    
'''



def crear_archivo():
    nombre = input("Nombre del archivo: ")
    with open(nombre, "w") as arcivo: 
        print("Archivo creado correctamente") 
        
    escribir_archivo() 