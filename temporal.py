def agregar_texto(): 
    nombre = input("Nombre del archivo:")
    texto = input("texto a agregar:")
    
    with open(nombre, "a") as archivo:
        archivo.write("\n" + texto)
        
    print("Texto agregado correctamente")
    
agregar_texto() 


def leer_archivo():
    #nombre = input("Nombre del archivo: ")
    nombre = input("Nombre del archivo: ")
    
    try: 
        with open(nombre, "r") as archivo:
            contenido = archivo.read()
            os.system("cls")
            print("\nContenido del archivo:")
            print(contenido)
            print('---------------')
            archivo.seek(0)
            contenido = archivo.read() 
            print(contenido) 
            
            
    except FileNotFoundError:
        print("El archivo no existe")
        
leer_archivo()       