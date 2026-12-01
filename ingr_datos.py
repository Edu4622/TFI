from colorama import init, Fore, Style
import grafica

init()

def ingresar_float(mensaje="un número"):
    """
    Ingresa y valida un número tipo float. Si no ingresa un número valido, luego de tres intentos, vuelve al menú principal.

        Parámetros:
            mensaje (str): permite modificar el texto que invita a ingresar un numero.

        Retorna (float/None): 
            Un numero tipo float o None si no ingresó un número válido.
    """

    intentos = 0
    
    while intentos < 3:
        
        try:
            print(Fore.LIGHTBLUE_EX)
            numero = float(input(f"\n\tIngrese {mensaje}: "))
            if numero > 0:
                return numero
            else:
                intentos += 1
                if intentos == 3:
                    return None
                grafica.precaucion(["ERROR. Debe ingresar numeros positivos", f"Tiene {3-intentos} intentos mas"])
               
                #print(Fore.LIGHTBLUE_EX)
        
        except ValueError:
            intentos += 1
            if intentos == 3:
                return None
            grafica.precaucion(["ERROR. Debe ingresar numeros positivos", f"Tiene {3-intentos} intentos mas"])




def ingresar_int(mensaje="un numero", inicio = 1, fin = 100000):
    """
    Ingresa y valida un número tipo int. Si no ingresa un número valido, luego de tres intentos, vuelve al menú principal.
        Parámetros: 
        mensaje: permite modificar el texto que invita a ingresar un numero.
        inicio/fin: indican el rango dentro del cual debe estar el número a ingresar.
    Retorna (int/None): 
                Un numero tipo int o None si no ingresó un número válido.

    """

    intentos = 0
    
    while intentos < 3:
        
        try:
            print(Fore.LIGHTBLUE_EX)
            numero = float(input(f"\n\tIngrese {mensaje} ({inicio}/{fin}): "))
            if numero == 0.0:
                return numero
            if numero in range(inicio, fin+1):
                return int(numero)
            else:
                intentos += 1
                if intentos == 3:
                    return None
                grafica.precaucion([f"[ERROR]. Debe ingresar un numero valido. ({inicio}/{fin})",f"Tiene {3-intentos} intentos mas" ])
                       
        except ValueError:
            # print(Style.RESET_ALL)
            intentos += 1
            if intentos == 3:
                return None
            grafica.precaucion([f"[ERROR]. Debe ingresar un numero valido. ({inicio}/{fin})",f"Tiene {3-intentos} intentos mas" ])            
            


def ingresar_txt(mensaje="un texto", opcional=False):
    """
    Ingresa, elimina espacios en blanco, antes y después del texto, y lo capitaliza. Si el texto es obligatorio (opcional = False) permite tres intentos para ingresarlo, luego vuelve al menú principal.

    Parámetros: 
        mensaje: indica al usuario que dato debe ingresar.
        opcional: si su valor es True permite no ingresar texto.
    Retorna (str/None): 
        El texto ingresado. Eventualmente, si opcional es True, puede devolver None

    """
    if opcional:
            nombre = input(f"\n\tIngrese{mensaje}: ").strip().capitalize()
            return nombre
    intentos = 0
    print(Fore.LIGHTBLUE_EX)
    print(f"\n\tIngrese {mensaje}\n\tTiene {3-intentos} intentos")

    while intentos < 3:
            
            nombre = input(f"\n\t{mensaje}: ").strip().capitalize()
           
            if nombre == "" or nombre == " ":
                intentos += 1
                if intentos==3:
                    return None
                
                else:
                    grafica.precaucion(["Error. Ingrese un nombre valido.", f"Tiene {3-intentos} intentos mas"])
                    
 
                
            else:
                #datos_erroneos = False
                return(nombre)
       


def ingresar_opcion_menu(lista_opciones, mensaje="", inicio=1, fin=100):
    """
    Devuelve una opcion de las desplegadas en un menú.
        Parámetros: 
            lista_opciones (list): es una lista con los textos de cada opción del menú. Esta lista se pasa a la función *grafica.genera_menu()* para que "dibuje" el menú.
            mensaje(str): le indica al usuario en que menú se encuentra.
            inicio/fin: le indica a el usuario, los valores limites de las opciones del menú que puede elegir.
        Retorna (int/None): 
            Un número int que indica una de las opciones del menú o None si no eligió una opción válida. 
    """

    grafica.encabezado(titulo=mensaje)
    grafica.genera_menu(lista_opciones)

               
    opcion = ingresar_int(" una opcion", inicio, fin)
   
    if opcion == None:
        return 
    elif (opcion>=inicio and opcion<=fin):
        return opcion
    else:
        return None
    
def ingresar_S_N(mensaje="Ingrese opción"):
    """
     Permite elegir entre Si ("S") o No ("N").
        Parámetros:
            mensaje (str): texto que orienta al usuario, sobre que debe ingresar.
        Retorna (str/None): 
            La opción elegida o None si no ingresó una opción válida.
    """
    intentos = 0
    print(Fore.LIGHTBLUE_EX)
    print(f"\nIngrese {mensaje} (S/N):\nTiene {3-intentos} intentos")

    while intentos < 3:
            
            opcion = input(f"\n{mensaje}: ").strip().capitalize()
            
            if opcion == "" or not (opcion[0] == "S" or opcion[0] == "N"):
                intentos += 1
                if intentos==3:
                    return None
                
                else:
                    print(Fore.RED)
                    print("Error. Ingrese 'S' o 'N', exclusivamente.")
                    print(f"Tiene {3-intentos} intentos mas")
                    print(Fore.LIGHTBLUE_EX)
                
            else:
                return(opcion[0])
 

