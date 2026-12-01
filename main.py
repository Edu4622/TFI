import os
import crud
from datetime  import datetime
from grafica import encabezado, genera_menu,aviso, precaucion, alerta





# crea base de datos y registro de eventos (logs) si no existen.
crud.crear_db()
# ------------------------------------------------------------------------------------------......
# Genera menun principal 
fin = False
# AMARILLO = "\033[93m"
# RESET = "\033[0m"
while not fin:

        encabezado(titulo="Sistema de Gestion de Productos")
        opciones = ["Ingresar productos", "Listar productos", "Buscar producto", "Modificar datos de producto", "Eliminar productos", "Productos con Stock mínimo", "Salir del programa"]
        genera_menu(opciones, titulo="Menu Principal")
 

        opcion_txt = input(f"\n\t     Elija opcion(1/{len(opciones)}): ")
        
        match opcion_txt:
                case "1":
                        crud.agregar_producto()

                case "2":
                        crud.leer_db()
                case "3":
                        crud.buscar_producto()
                case "4":
                        crud.modificar_datos()
                case "5":
                        crud.borrar_producto()
                case "6":
                        crud.cantidad_minima()
                case "7":
                        aviso(["El programa se cierra. Gracias por utilizarlo"])
                        fin = True
                case _:
                        precaucion(["Ingrese una opcion valida. Si desea salir, oprima 7"])
        
        