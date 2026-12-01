
  
# Trabajo final integrador

## Curso de Python - TalentoTech. 

### Gestión de base de datos de productos de un Supermercado
## Tabla de contenidos  

-  [1. Modulo main.py](#modulo-main.py)  
-  [2. Modulo crud.py](#modulo-crud.py)
-  [3. Modulo ingresar_datos.py](#modulo-ingresar_datos.py)
-  [4. Modulo grafica.py](#modulo-grafica.py)
-  [5. Modulo utils.py](#modulo-utils.py)
-  [6. Requisitos ](#requisitos)  
-  [7. Uso](#uso)
-  [8- Contribuir](#contribuir)
-  [9. Licencia](#licencia) 

## 1. Modulo main.py
Modulo principal del programa, donde se inicia y tiene la estructura central de distribución a las diferentes funciones mediante una instrucción match/case.

## 2. Modulo crud.py

Contiene las funciones CRUD del programa.

### Funciones
- ###  crear_db()
>* Crea la base de datos "inventario.db" si no existe. También crea la tabla 'productos'
>* parámetros: No tiene
>* Retorna: None.

- ###  agregar_productos()  
> - Ingresa los datos de un producto (id, nombre, descripción, cantidad, precio, categoría) llamando a funciones del modulo **ingresar_datos.py**
> - Parámetros: Ninguno
> - Retorna: None

- ###   leer_db()
> - Lee los registros de la base de datos y los envía a *grafica.listado()* para mostrar el listado. 
> - Parámetros: ninguno
> - Retorna: None

- ### borrar_producto()
> - Borra el producto indicado por el Id.
> - Parámetros: ninguno
> - Retorna: None.

- ###  buscar_producto()
> - Busca productos según un criterio de busqueda: por id, por nombre (parcial), por Categoría.
> - Parámetros: ninguno
> - Retorna: None.

- ### cantidad_minima()
> - Busca los productos cuyos stock sea menor a uno fijado por el usuario.
> - Parámetros: ninguno
> - Retorna: None

- ###  modificar_datos()
> - Permite modificar los campos "Cantidad" o "Precio" del producto identificado por su Id.
> - Parámetros: ninguno
> - Retorna: None

## 3. Modulo ingresar_datos.py
Contiene las funciones relacionadas con el ingreso de diferente tipo de datos.
### Funciones
- ### ingresar_float(mensaje="un número")
> - Ingresa y valida un número tipo float. El usuario tiene tres oportunidades para ingresarlo. Si se equivoca y no ingresa un número valido, luego de tres intentos, vuelve al menú principal.
> - Parámetros:
> -- mensaje(str): permite modificar el texto que invita a ingresar un numero.
> - Retorna (float/None): un numero tipo float o None si no ingresó un número válido.

- ### ingresar_int(mensaje="un número", inicio=1, fin=100000)
> - Ingresa y valida un número tipo int. El usuario tiene tres oportunidades para ingresarlo. Si se equivoca y no ingresa un número valido, luego de tres intentos, vuelve al menú principal.
> - Parámetros: 
> -- mensaje (str): permite modificar el texto que invita a ingresar un numero.
> -- inicio/fin(int/int): indican el rango dentro del cual debe estar el número a ingresar.
> - Retorna (float/None): un numero tipo int o None si no ingresó un número válido.

 - ### ingresar_txt(mensaje="un texto", opcional=False)
> - Ingresa, elimina espacios en blanco, antes y después del texto, y lo capitaliza. Si el texto es obligatorio (opcional = False) permite tres intentos para ingresarlo, luego vuelve al menú principal.
> - Parámetros: 
> -- mensaje (str): indica al usuario que dato debe ingresar.
> -- opcional (bool): si su valor es True permite no ingresar texto.
> - Retorna (str/None):
> -- El texto ingresado. Eventualmente, si opcional es True, puede devolver None
- ###  ingresar_opcion_menu(lista_opciones, mensaje="", inicio=1, fin=100)
> - Devuelve una opcion de las desplegadas en un menú.
> - Parámetros: 
> -- lista_opciones (list): es una lista con los textos de cada opción del menú. Esta lista se pasa a la función *grafica.genera_menu()* para que "dibuje" el menú.
> -- mensaje (str): le indica al usuario en que menú se encuentra.
> -- inicio/fin (int/int): le indica a el usuario, los valores limites de las opciones del menú que puede elegir.
> - Retorna (int/None): un número que indica una de las opciones del menú o None si no eligió una opción válida. 
> 
- ### ingresar_S_N(mensaje="Ingrese opción")
> - Permite elegir entre Si ("S") o No ("N").
> -- Parámetros:
> -- mensaje (str): texto que orienta al usuario, sobre que debe ingresar.
> - Retorna (str/None): 
> --  La opción elegida o None si no ingresó una opción válida.

## 4. Modulo grafica.py 
Contiene las funciones que forman recuadros con caracteres ANSI. También utiliza las funciones provistas por colorama.
### Funciones
- ### encabezado(ancho=100, alto=5, titulo=" ")
>- Dibuja un recuadro con caracteres ANSI con el ancho y alto indicado, encerrando el titulo.
> - Parámetros:
> -- ancho, alto (int/int): indican las dimensiones del rectángulo. 
> -- titulo (str): es el texto que se mostrará en el rectángulo.
> - Retorna:
> -- None
> 

> ### genera_menu(opciones, titulo="", ancho=100)
> - Dibuja un recuadro dentro del cual se muestra el menú con las opciones que pasan como parámetro.
> - Parámetros:
> -- opciones (list): son las opciones del menú.
> -- titulo (str): Titulo del menú.
> -- ancho (int): ancho del recuadro que contiene al menú.
> - Retorna: None

> ### listados(lista=[])
> - Dibuja un recuadro con los valores que recibe en el parámetro lista
> - Parámetro:
> -- lista: es una lista con los valores de los campos a mostrar en el listado.
> - Retorna: None

> ### recuadro_txt(ancho=100, lista=[])
> - Dibuja un recuadro con ancho = 100 y largo dependiendo del texto pasado en lista.
> - Parámetros:
> -- Ancho (int): es el ancho del recuadro.
> -- lista (int): lista con una o mas líneas de texto como elementos.
> - Retorna: None

> ### aviso(txt=[])
> - Dibuja un recuadro de color verde con el texto pasado como argumento. Usa la función recuadro_txt para dibujar el recuadro.
> - Parámetros:
> -- txt (str): lista con el texto a mostrar
> - Retorna: None
> ### precaucion(txt=[])
> - ídem anterior pero el recuadro y el texto se muestran en color amarillo.
> ### alerta(txt=[])
> - ídem anterior pero el recuadro y el texto se muestran en color rojo.

## 5. Modulo utils.py 
Contiene funciones varias.
### Funciones  
> ### registrar_evento(nivel, mensaje)
> - registra eventos, como errores o operaciones exitosas en un log (inventario.log), junto con la fecha y hora cuando ocurrió.
> - Parámetros:
> -- nivel(str): indica el tipo de mensaje (ERROR, INFO, por ejemplo)
> -- mensaje(str): el texto que indica lo ocurrido y que se graba en el archivo.
> - Retorna: None
> ### ejecutar_orden(orden_sql, parametros=(), retornar_datos=False)
> - Ejecuta las ordenes sql, dentro de un entorno controlado.
> - Parámetros:
> -- orden_sql(str): la orden a ejecutar.
> -- parametros(varios): si son necesarios, los parámetros de la orden
> -- retornar_datos: si la orden debe retorna datos, este parámetro se pone en True.
> - Retorna: los datos que puedan corresponder según la orden sql, lo que se indica con el parámetro retornar_datos.
> 
## 6. Requisitos
- Python 3.12.3
> -- Se probó con Python 3.12.3 en Linux Mint. Suponemos que funciona con versiones anteriores de Python, pero hay que probarlas.
- La Terminal debe soportar 100 o más caracteres de ancho
  

## 7. Uso
- En Linux
 ```bash 
 python3 main.py
 ``` 
 - En Windows 
 ```bash 
 python3 main.py
 ``` 


## 8. Contribuir
 Las contribuciones son bienvenidas.  Por favor: 
 1. Haz fork del repositorio
 2. Crea una rama (`git checkout -b feature/nueva-funcionalidad`) 
 3. Haz commit (`git commit -m 'Añadir nueva funcionalidad'`) 
 4. Push a la rama (`git push origin feature/nueva-funcionalidad`) 
 5. Abre un Pull Request 
## 9. Licencia 

- Todavía no conozco el alcance de las diferentes licencias, así que, por ahora, no tiene ningún tipo de licencia. Es de uso libre.
