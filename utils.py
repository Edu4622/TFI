import os, sqlite3
from datetime import datetime
import grafica

CARPETA_LOGS = "logs"
RUTA_LOGS = f"{CARPETA_LOGS}/inventario.log"

os.makedirs(CARPETA_LOGS, exist_ok=True)

# -----------------------------------------------------------------------
def registrar_evento(nivel, mensaje):

    """
    Registra eventos, como errores o operaciones exitosas en un log (inventario.log), junto con la fecha y hora de ocurrencia.
    
    Parámetros:
        nivel(str): indica el tipo de mensaje (ERROR, INFO, por ejemplo)
        mensaje(str): el texto que indica lo ocurrido y que se graba en el archivo.

    Retorna: None
    """

    fecha_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    linea = f"{fecha_hora} | {nivel} | {mensaje}\n"
    with open(RUTA_LOGS,"a", encoding="utf-8") as archivo:
        archivo.write(linea)

# ----------------------------------------------------------------------
# comienzo función orden sql
def ejecutar_orden(orden_sql, parametros=(), retornar_datos=False):
    """
        Ejecuta ordenes sql en un ambiente controlado para detectar errores
        
        Parametros:
                 orden_sql(str): La orden sql a ejecutar
                 parametros(tupla): Argumentos de la orden
                 retornar_datos: indica si devuelve datos (True)
        
        Retorna: segun el valor de retornar_datos, devolverá o no datos.
    """

    conexion = sqlite3.connect("inventario.db")
    try:
        cursor = conexion.cursor()
        cursor.execute(orden_sql, parametros)

        if retornar_datos:
            return cursor.fetchall

        conexion.commit()
        return cursor.rowcount

    except sqlite3.Error as error:
        grafica.alerta([f"Error en la base de datos: {error}", "Informe al responsable del Sistema"])
        registrar_evento("ERROR", f"Error en la base de datos: {error}")
        conexion.rollback()
        if retornar_datos:
            return []
        else:
            return None

    finally:
        conexion.close()