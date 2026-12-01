import sqlite3
from colorama import Fore, init
import ingr_datos
import grafica, utils


"""
Este modulo incluye las siguientes funciones:
crear_db()
leer_db()
agregar_producto()
actualizar_prod()
borrar_producto
busqueda_prod()
Reporte_cantidad()
"""


init()

categorias = ["Almacen","Carnicería", "Verdulería", "Lacteos", "Fiambreria", "Bebidas",
    "Aseo Pers.", "Limpieza"]


def crear_db():

    """
    Crea la base de datos "inventario.db" si no existe. También crea la tabla 'productos'
        Args: 
            No tiene
        Return:
            None.
    """
    orden_sql = """
                CREATE TABLE IF NOT EXISTS productos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL,
                    descripcion TEXT,
                    cantidad INT NOT NULL CHECK(cantidad >= 0),
                    precio REAL NOT NULL CHECK(precio >= 0),
                    categoria TEXT NOT NULL)
                """
    utils.ejecutar_orden(orden_sql)
    utils.registrar_evento("INFO ", "Inicio de sesión. Tabla 'productos' verificada")
    

def agregar_producto():
    """
    Ingresa los datos de un producto (id, nombre, descripción, cantidad, precio, categoría) llamando a funciones del modulo **ingresar_datos.py**
        Parámetros: Ninguno
        Returns: None
    """

    grafica.encabezado(titulo = "Ingresar producto nuevo")

#--------Ingreso del nombre del producto---------------
    nombre = ingr_datos.ingresar_txt("Nombre del producto ")
    if nombre==None:
        grafica.alerta(["No ingresó datos validos. Volvemos al menú principal"])
        return None

#--------Ingreso de la descripcion del producto -------------    
    descripcion = ingr_datos.ingresar_txt(" descripción (opcional)", True)
    if descripcion==None:
        grafica.alerta(["No ingresó datos validos. Volvemos al menú principal"])
        return None
    
#--------Ingreso de la cantidad (stock) ---------------------
    cantidad = ingr_datos.ingresar_int("cantidad")
    if cantidad == None:
            grafica.alerta(["No ingresó datos validos. Volvemos al menú principal"])
            return None

#---------Ingreso del precio ---------------------------------
    precio = ingr_datos.ingresar_float("precio")
    if precio == None:
            grafica.alerta(["No ingresó datos validos. Volvemos al menú principal"])
            return None         

#---------Ingreso de la categoria-----------------------------
    opcion = ingr_datos.ingresar_opcion_menu(categorias, "Categorias", inicio=1, fin=len(categorias))
    if opcion == None:
         grafica.alerta(["La opcion elegida no es valida. Volvemos al menu principal"]) 
         return
    else:
         categoria = categorias[opcion-1]
         
    
#--------------- agregar datos a la base de datos --------------
    
    
    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()    
    
    try:
        cursor.execute("BEGIN TRANSACTION")

        cursor.execute("INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria) VALUES (?,?,?,?,?)", (nombre, descripcion, cantidad, precio, categoria ))
        conexion.commit()
        grafica.aviso(["Producto ingresado con exito"])
        utils.registrar_evento("INFO ", "Producto ingresado con exito")

    except sqlite3.Error as error:
        conexion.rollback()
        grafica.alerta([f"Error al registrar el producto. Error:  {error}","Comunicarse con el Administrador del Sistema"])
        utils.registrar_evento("ERROR", f"Error al registrar el producto. Error:  {error}")
        

    finally:
         conexion.close()

# fin de funcion agregar_prod()
#------------------------------------------------------------------------
# inicio funcion leer()

def leer_db():
    """
    Lee los registros de la base de datos y los envía a *grafica.listado()* para mostrar el listado. 
        Parámetros: ninguno
        Retorna: None
    """

    #grafica.encabezado(titulo="Lista de productos")
    opciones = ["Ordenado por Id", "Ordenado por producto", "Ordenado por Categoria"]
    opcion = ingr_datos.ingresar_opcion_menu(opciones, "Listado de Productos", inicio=1, fin=len(opciones))

    if opcion == None:
        grafica.alerta(["La opcion elegida no es valida. Volvemos al menu principal"]) 
        return
    
    match opcion:
        case 1:
            orden = "SELECT * FROM productos"
        case 2:
            orden = "SELECT * FROM productos ORDER BY nombre"
        case 3:
            orden = "SELECT * FROM productos ORDER BY categoria"



    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()
    
    # * = id, nombre, descripcion, cantidad, precio, categoria 
    try:
        
        cursor.execute(orden)
        lista_productos = cursor.fetchall()
        grafica.listados(lista=lista_productos)
                          
    except sqlite3.Error as error:
         grafica.alerta([f"Error al consultar la base de datos: {error}","Comuniquese con el Administrador del Sistama"])
         utils.registrar_evento("ERROR",f"Error al consultar la base de datos: {error}")
        
    finally:
        conexion.close()

# fin de funcion leer()
# ----------------------------------------------------------------
# inicio funcion borrar_producto()
def borrar_producto():
    """
    Borra el producto indicado por el Id.
        Parámetros: ninguno
        Retorna: None.
    """
    grafica.encabezado(titulo="Eliminar producto")
    print(Fore.GREEN)
    lista_txt = ("Para poder borrar un producto necesita conocer el Id.", "Si no lo conoce, busquelo previamente en las opciones del menu principal", "'2.- Listar productos' o '3.- Buscar productos'.", "Para volver al menú principal, marque 0 (cero)")
        
    grafica.recuadro_txt(100, lista_txt)
    id_del = ingr_datos.ingresar_int(mensaje=" Id ")

    if id_del == 0.0:
        grafica.alerta(["Operacion cancelada. Volvemos al menu pricipal"])
        return

    try:
        with sqlite3.connect("inventario.db") as conexion:
            cursor = conexion.cursor()
            cursor.execute("SELECT * FROM productos WHERE id = ?", (id_del,))
            prod_del = cursor.fetchone()
            if prod_del == None:
                grafica.precaucion(["El producto solicitado no existe"])
                return
            else:
                print("El id corresponde a este producto")
                grafica.listados(lista = [prod_del])
                opcion = input(f"\n{Fore.LIGHTYELLOW_EX}\tEsta operación no se puede volver atras.\n\tDesea borrarlo (S/N): ").strip().capitalize()
                if opcion[0] == "S":
                    cursor.execute("DELETE FROM productos WHERE id = ?", (id_del,))
                    grafica.aviso(["Operacion de borrado ejecutada exitosamente."])

                elif opcion[0] == "N":
                    grafica.precaucion(["La operacion de borrado se cancela. Volvemos al menu principal"])
                    return
                else:
                    grafica.precaucion(["Ingresó una opcion no válida. Volvemos al menu principal"])
                    return

    except sqlite3.Error as e:
        grafica.alerta([f"La operación no se concretó porque ocurrió un error en la base de datos: {e}","Comuniquese con el Administrador del Sistema"])

    finally:
        conexion.close()    
        

# fin funcion borrar_producto()
#----------------------------------------------------------------------------------------------
# inicio funcion buscar producto

def buscar_producto():
    """
    Busca productos según un criterio de busqueda: por id, por Nombre (puede ser parcial), por Categoría.
        Parámetros: ninguno
        Retorna: None.
    """

    #grafica.encabezado(titulo="Buscar producto")
    print(Fore.GREEN)
    opciones = ("Buscar por id", "Buscar por nombre", "Buscar por categoria")
    opcion = ingr_datos.ingresar_opcion_menu(opciones, "Busqueda de producto", inicio=1, fin=len(opciones))

    if opcion == None:
        grafica.precaucion([f"La opcion elegida no es valida. Volvemos al menu principal"])
        return

    try:
        match opcion:
            case 1:
                id_buscado = ingr_datos.ingresar_int(mensaje=" Id ")
                orden = ("SELECT * FROM productos WHERE id = ?", (id_buscado,))
                
            case 2:
                nombre_busc = "%"+ingr_datos.ingresar_txt("nombre ")+"%"
                orden = ("SELECT * FROM productos WHERE nombre LIKE ?", (nombre_busc,))
                
            case 3:
                grafica.genera_menu(opciones=categorias, titulo="Elegir Categoria,")
                opcion = ingr_datos.ingresar_int(mensaje=" Categoria") 
                cat_buscada = categorias[opcion-1]
                orden = ("SELECT * FROM productos WHERE categoria = ?", (cat_buscada,))

            case _:
                grafica.precaucion(["Opcion no valida"])

        with sqlite3.connect("inventario.db") as conexion:
            cursor = conexion.cursor()
            cursor.execute(*orden)
            prod_busc = cursor.fetchall()
            
            if prod_busc == []:
                grafica.precaucion(["El producto solicitado no existe"])
                return
            else:
                print("Resultado de la busqueda")
                grafica.listados(lista = prod_busc)
                return
    except sqlite3.Error as e:
            grafica.alerta(["La operación no se concretó porque ocurrió un error",f"en la base de datos: {e}", "Contacte al Administrador del Sistema"])
        
# termina funcion buscar_producto()
#-------------------------------------------------------------------------------------------
# empieza funcion cantidad_minima()
def cantidad_minima():
    """
    Busca los productos cuyos stock sea menor a uno fijado por el usuario.
        Parámetros: ninguno
        Retorna: None
    """

    grafica.recuadro_txt(100,["Productos con stock mínimo"])
    cant_min=ingr_datos.ingresar_int(" cantidad minima ")
    
    if cant_min == None:
        grafica.precaucion(["El dato ingresado no es válido. Volvemos al menu principal"])
        return
    try:

        with sqlite3.connect("inventario.db") as conexion:
            cursor = conexion.cursor()
            cursor.execute("SELECT * FROM productos WHERE cantidad <= ?", (cant_min,))
            lista_cant_min = cursor.fetchall()
            if lista_cant_min == []:
                grafica.aviso(["No hay productos con stock menor al indicado"])
                return
            else:
                print("Resultado de la busqueda")
                grafica.listados(lista = lista_cant_min)
                return
            
    except sqlite3.Error as e:
        grafica.alerta(["La operación no se concretó porque ocurrió un error",f"en la base de datos: {e}", "Contacte al administrador del Sistema"])
        utils.registrar_evento("ERROR ", f"Error en la base de datos: {e}" )
    finally:
        conexion.close()    

      
def modificar_datos():
    """
    Busca los productos cuyos stock sea menor a uno fijado por el usuario.
        Parámetros: ninguno
        Retorna: None
    """


    grafica.aviso(["Modificacion de datos", "Para elegir un producto para modificar sus datos necesita conocer el Id.", "Si no lo conoce, busquelo previamente en las opciones del menu principal", "'2.- Listar productos' o '3.- Buscar productos'.", "Para volver al menú principal, marque 0 (cero)"])
    id_mod = ingr_datos.ingresar_int(mensaje=" Id ")
    
    if id_mod == 0.0:
        grafica.precaucion(["Operacion cancelada. Volvemos al menu principal"])
        return

    with sqlite3.connect("inventario.db") as conexion:
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM productos WHERE id = ?", (id_mod,))
        prod_mod = cursor.fetchone()
        if prod_mod == None:
            grafica.precaucion(["El producto solicitado no existe", "Volvemos al Menu Principal"])
            return
        else:
            print("El id corresponde a este producto")
            grafica.listados(lista = [prod_mod])
            
    modificar_datos = ("Cantidad","Precio")
    opcion =ingr_datos.ingresar_opcion_menu(modificar_datos,"Elija que dato desea modificar")
    match opcion:
        case 1:
            cant_nueva =ingr_datos.ingresar_int(" la nueva cantidad")
            if cant_nueva == None:
                grafica.precaucion(["El dato ingresado no es válido. Volvemos al menú principal"])
                return
            cant_vieja = prod_mod[3]
            grafica.aviso([f"Va a realizar el siguiente reemplazo", f"Cantidad actual: {cant_vieja}", f"Cantidad nueva:  {cant_nueva}"])
            confirmacion = ingr_datos.ingresar_S_N("confirmacion de la operación")
            if confirmacion == "N":
                grafica.precaucion(["Operacion Cancelada", "Volvemos al Menu Principal"])
                return
            elif confirmacion == None:
                grafica.alerta(["Dato invalido. La operacion se cancela", "Volvemos al Menu Principal."])
                return

            orden = ("UPDATE productos SET cantidad = ? WHERE id = ?", (cant_nueva, id_mod))
        
        case 2:
            precio_nuevo =ingr_datos.ingresar_float(" el nuevo precio ")
            if precio_nuevo == None:
                grafica.precaucion(["El dato ingresado no es válido. Volvemos al menú principal"])
                return
            precio_viejo = prod_mod[4]
            grafica.aviso([f"Va a realizar el siguiente reemplazo", f"Precio actual: {precio_viejo}", f"Precio nuevo:  {precio_nuevo}"])
            confirmacion = ingr_datos.ingresar_S_N("confirmacion de la operación")
            if confirmacion == "N":
                grafica.precaucion(["Operacion Cancelada", "Volvemos al Menu Principal"])
                return
            elif confirmacion == None:
                grafica.alerta(["Dato invalido. La operacion se cancela", "Volvemos al Menu Principal."])
                return

            orden = ("UPDATE productos SET precio = ? WHERE id = ?", (precio_nuevo, id_mod))

        case _ :
            grafica.alerta(["Opcion no válida. La operación se cancela", "Volvemos al Menú principal"])
            return

    

    with sqlite3.connect("inventario.db") as conexion:
        cursor = conexion.cursor()
        cursor.execute(*orden)     
        if cursor.rowcount != 0:
            grafica.aviso(["Operación realizada con exito"])  
        
        


if __name__ == "__main__":
    crear_db()
    #agregar_producto()   
    #leer_db()
    #borrar_producto()
    #buscar_producto()
    #cantidad_minima()
   #modificar_datos()
