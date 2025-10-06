
def mostrar_menu():
    """
    Muestra el menu de opciones en pantalla.
    No recibe ningun parametro.
    
    """

    menu = """
    Bienvenidos al menu de opciones:

    1- Cargar Matriz de datos.
    2- Agregar personaje a la Matriz.
    3- Mostrar existencias.
    4- Mostrar existencias personajes Human.
    5- Mostrar existencias personajes que no sean Human.
    6- Mostrar detalle maximo 15 caracteres.
    7- Mostrar Saiyan.
    8- Mostrar mas poderoso.
    9- Mostrar mas inteligente.
    10- Mostrar personajes con menor velocidad que el promedio.
    11- Filtrar personajes cuyo poder no superen el poder de personajes de raza Saiyan.
    12- Filtrar personajes de género No-Binario que posean la más alta velocidad.
    13- Calcular el promedio de inteligencia y poder de los personajes que sean de raza Android.
    14- Filtrar personajes que NO sean raza Kryptonian, mostrar la info completa de los que superen o igualen el promedio de poder de personajes de raza Kryptonian.
    15- Mostrar la info de los personajes NO saiyan cuyos stats estén por debajo del índice de ataque Saiyan.
    16- Ordenar por Más Inteligente.
    17- Ordenar por Menos Inteligente, solo personajes cuya raza no sea Human.
    18- Ordenar por Más Poder solo personajes cuya raza no sea Human.
    19- Ordenar por Más Velocidad.
    20- Ordenar personalizado: Ordenar la matriz según lo siguiente:
        Todos los personajes deben estar agrupados por Raza
        Cada personaje de cada raza, debe estar ordenado según poder DES en su raza.
        Las Razas en la matriz deben aparecer de forma Alfabética
    21- Trasponer datos ordenada por Raza ASC.
    22- Salir de la aplicacion. 

    """
    print(menu)

def mostrar_lista_filtrada(lista: list):
    """
    Muestra por consola una lista filtrada con formato.

    Args:
        lista_filtrada (list[list]): Lista de personajes filtrados.
    """
    for fila in lista:
        print(", ".join(str(dato) for dato in fila))
        

