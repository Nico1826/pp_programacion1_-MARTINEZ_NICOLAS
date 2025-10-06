import validaciones
from salidas import mostrar_lista_filtrada
from ordenamiento import order_selection
from calculos import calcular_promedio_columna

def crear_matriz(lista_nombre_heroes_pp: list, lista_alias_pp: list,
                lista_razas_pp: list, lista_generos_pp: list,
    	        lista_poderes_pp: list, lista_inteligencias_pp:list,
                lista_velocidades_pp: list) -> list[list]:
    """
    Crea la matriz base con la que vamos a trabajar.

    Args:
        lista_nombre_heroes_pp (list): Nombres de los personajes.
        lista_alias_pp (list): Alias de los personajes.
        lista_razas_pp (list): Raza de los personajes.
        lista_generos_pp (list): Genero de los personajes.
        lista_poderes_pp (list): Poderes de los personajes.
        lista_inteligencias_pp (list): Inteligencia de los personajes.
        lista_velocidades_pp (list): Velocidad de los personajes.

    Returns:
        matriz_personajes : list[list]
    
    """

    matriz_personajes = [
        lista_nombre_heroes_pp,
        lista_alias_pp,
        lista_razas_pp,
        lista_generos_pp,
        lista_poderes_pp,
        lista_inteligencias_pp,
        lista_velocidades_pp
        ]
    
    return matriz_personajes


def obtener_existencias(matriz: list[list]) -> int:
    """
    Devuelve la cantidad de personajes existentes en la matriz.

    Args:
        matriz (list[list]): Matriz de personajes.

    Returns:
        int: Cantidad total de personajes almacenados.
    """
    return len(matriz[0])

def agregar_nuevo_personaje(matriz: list[list]):
    """
    Solicita datos de un nuevo personaje por consola y lo agrega a la matriz principal.

    Args:
        matriz (list[list]): Matriz de personajes donde se insertarán los nuevos datos.
    """
    print("\n=== Agregar nuevo personaje ===")
    nombre = validaciones.validar_texto("Nombre")
    alias = validaciones.validar_texto("Alias")
    raza = validaciones.validar_texto("Raza")
    genero = validaciones.validar_texto("Género")
    inteligencia = validaciones.validar_numero(0, 100, "inteligencia")
    poder = validaciones.validar_numero(0, 100, "poder")
    velocidad = validaciones.validar_numero(0, 100, "velocidad")
    matriz[0].append(nombre)
    matriz[1].append(alias)
    matriz[2].append(raza)
    matriz[3].append(genero)
    matriz[4].append(inteligencia)
    matriz[5].append(poder)
    matriz[6].append(velocidad)
    print("Personaje agregado correctamente.")

def trasponer_matriz(matriz_personajes: list[list]) -> list[list]:
    """
    Transpone una matriz intercambiando filas por columnas.

    Args:
        matriz_personajes (list[list]): Matriz original con los personajes.

    Returns:
        matriz_traspuesta
    """
    matriz_traspuesta = []
    cant_col_matriz_personajes = len(matriz_personajes[0])

    for columna_personajes in range(cant_col_matriz_personajes):
        fila_traspuesta = []

        fila_traspuesta = recorrer_fila_matriz_personajes(matriz_personajes, columna_personajes, fila_traspuesta)
        matriz_traspuesta.append(fila_traspuesta)

    return matriz_traspuesta

def recorrer_fila_matriz_personajes(matriz_personajes, columna_personajes, fila_traspuesta) -> list:
    """
    Toma los elementos de una columna y los agrega a una fila de la matriz traspuesta.

    Args:
        matriz_personajes (list[list]): Matriz original.
        columna_personajes (int): Indice de columna a recorrer.
        fila_traspuesta (list): Lista que acumula los valores de esa columna.

    Returns:
        list: Fila generada para la matriz traspuesta.
    """
    for fila_personajes in range(len(matriz_personajes)):
        dato_col_fila_matriz_personajes = matriz_personajes[fila_personajes][columna_personajes]
        fila_traspuesta.append(dato_col_fila_matriz_personajes)

    return fila_traspuesta
def formatear_matriz(matriz_traspuesta: list[list]):
    """
    Muestra por consola una matriz con formato prolijo (un personaje por línea).

    Args:
        matriz_traspuesta (list[list]): Matriz de personajes traspuesta.
    """
    for fila in matriz_traspuesta:
        print(", ".join(str(dato) for dato in fila))


def filtrar_dato_matriz_t(matriz_traspuesta:list[list], columna:str , dato_a_buscar: str, excluir: bool = False) -> list[list]:
    """
    Filtra la matriz según un valor dentro de una columna.

    Args:
        matriz_traspuesta (list[list]): Matriz de personajes.
        columna (str): Nombre del campo a buscar.
        dato_a_buscar (str): Valor a buscar en la columna.
        excluir (bool): Si es True, excluye los que contienen el valor. Por defecto es False.

    Returns:
        list[list]: Nueva lista con las filas que cumplen la condición.
    """
    indice = mapear_valor(columna)
    lista_filtrada = []

    for fila in matriz_traspuesta:
        contiene = str(dato_a_buscar).lower() in str(fila[indice]).lower()
        if (contiene and not excluir) or (not contiene and excluir):
            lista_filtrada.append(fila)
    
    return lista_filtrada

def mapear_valor(texto: str):
    """
    Asocia el nombre de un campo con su indice correspondiente en la matriz.

    Args:
        texto (str): Nombre del campo ('nombre', 'alias', 'raza', etc.).

    Returns:
        int: Indice correspondiente al campo.
    """
    match texto:
        case "nombre":
            return 0
        case "alias":
            return 1
        case "raza":
            return 2
        case "genero":
            return 3
        case "inteligencia":
            return 4
        case "poder":
            return 5
        case "velocidad":
            return 6
        case _:
            return None

def mostrar_matriz_truncada(matriz: list[list], max_car: int= 15):
    """
    Muestra la matriz truncando cada texto a una cantidad máxima de caracteres.

    Args:
        matriz (list[list]): Matriz con los datos a mostrar.
        max_car (int): Cantidad máxima de caracteres por campo (por defecto, 15).
    """
    for fila in matriz:
        print(truncar_fila(fila, max_car))

def truncar_fila(fila: list, max_car: int) -> str:
    """
    Recibe una fila de datos y devuelve un string con cada campo truncado.

    Args:
        fila (list): Fila de datos a truncar.
        max_car (int): Máxima cantidad de caracteres por elemento.

    Returns:
        str: Fila formateada con los textos truncados y separados por comas.
    """
    elementos_truncados = []
    for dato in fila:
        elementos_truncados.append(str(dato)[:max_car])
    
    return ", ".join(elementos_truncados)

def valor_maximo(matriz_traspuesta: list[list], columna):
    """
    Calcula el valor máximo de una columna numérica.

    Args:
        matriz_traspuesta (list[list]): Matriz con los datos.
        columna (str): Nombre de la columna a analizar.

    Returns:
        int: Valor máximo encontrado.
    """
    indice = mapear_valor(columna)
    max_valor = matriz_traspuesta[0][indice]

    for fila in matriz_traspuesta:
        if fila[indice] > max_valor:
            max_valor = fila[indice]
    
    return max_valor

def mostrar_maximo(matriz_traspuesta: list[list], columna):
    """
    Muestra los personajes que poseen el valor máximo en una columna dada.

    Args:
        matriz_traspuesta (list[list]): Matriz de personajes.
        columna (str): Columna a analizar.
    """
    max_valor = valor_maximo(matriz_traspuesta, columna)
    personajes_max_valor = filtrar_por_valor(matriz_traspuesta, columna, max_valor)

    for fila in personajes_max_valor:
        print(", ".join(str(dato) for dato in fila))

def filtrar_por_valor(matriz_traspuesta: list[list], columna, valor_max: int) -> list[list]:
    """
    Devuelve las filas de la matriz que coinciden con un valor especifico en una columna.

    Args:
        matriz_traspuesta (list[list]): Matriz de personajes.
        columna (str): Nombre de la columna.
        valor_max (int): Valor que deben igualar los personajes.

    Returns:
        list[list]: Lista con las filas filtradas.
    """
    indice = mapear_valor(columna)
    lista_filtrada = []

    for fila in matriz_traspuesta:
        if fila[indice] == valor_max:
            lista_filtrada.append(fila)

    return lista_filtrada


def filtrar_menor_promedio(matriz_traspuesta: list[list], columna: str) -> list[list]:
    """
    Filtra y muestra los personajes cuyo valor en una columna sea menor o igual al promedio general.

    Args:
        matriz_traspuesta (list[list]): Matriz con los datos de los personajes.
        columna (str): Nombre de la columna a comparar (por ejemplo: 'velocidad').

    Returns:
        list[list]: Lista de personajes que no superan el promedio de esa columna.
    """
    indice = mapear_valor(columna)
    promedio = calcular_promedio_columna(matriz_traspuesta, columna)
    lista_filtrada = []

    for fila in matriz_traspuesta:
        if fila[indice] <= promedio:
            lista_filtrada.append(fila)

    print(f"El promedio de {columna} es: {promedio:.2f}")
    return lista_filtrada

def filtrar_kryptonian(matriz_traspuesta: list[list]):
    """
    Filtra y muestra los personajes que no son de raza Kryptonian,
    pero tienen un poder igual o superior al promedio de poder de los Kryptonian.

    Args:
        matriz_traspuesta (list[list]): Matriz de personajes.

    Returns:
        None
    """
    kryptonian = filtrar_dato_matriz_t(matriz_traspuesta, "raza", "kryptonian", False)
    promedio_poder_kryptonian = calcular_promedio_columna(kryptonian, "poder")
    no_kryptonian = filtrar_dato_matriz_t(matriz_traspuesta, "raza", "kryptonian", True)
    indice_poder = mapear_valor("poder")
    lista_filtrada = []
    for fila in no_kryptonian:
        if fila[indice_poder] >= promedio_poder_kryptonian:
            lista_filtrada.append(fila)
    print(f"Promedio de poder de Kryptonians: {promedio_poder_kryptonian:.2f}")
    print(f"Personajes NO Kryptonian con poder mayor o igual al promedio Kryptonian:")
    mostrar_lista_filtrada(lista_filtrada)

def filtrar_debiles(matriz_traspuesta: list[list]):
    """
    Filtra y devuelve los personajes cuyo poder no supera el máximo poder
    alcanzado por los personajes de raza Saiyan.

    Args:
        matriz_traspuesta (list[list]): Matriz de personajes.

    Returns:
        list[list]: Lista de personajes con poder igual o inferior al de los Saiyan más poderosos.
    """
    saiyans = filtrar_dato_matriz_t(matriz_traspuesta, "raza", "Saiyan", False)
    max_poder_saiyan = valor_maximo(saiyans, "poder")
    
    lista_filtrada = []
    indice_poder = mapear_valor("poder")
    
    for fila in matriz_traspuesta:
        if fila[indice_poder] <= max_poder_saiyan:
            lista_filtrada.append(fila)
    return lista_filtrada 

def filtrar_saiyan_power(matriz_traspuesta: list[list]):
    """
    Muestra los personajes (no Saiyan) cuyos tres atributos principales
    (poder, inteligencia y velocidad) estén por debajo del índice de ataque Saiyan.

    El índice de ataque Saiyan se calcula como el promedio entre los promedios
    de poder, inteligencia y velocidad de los personajes de raza Saiyan.

    Args:
        matriz_traspuesta (list[list]): Matriz de personajes.

    Returns:
        None
    """
    saiyan = filtrar_dato_matriz_t(matriz_traspuesta, "raza", "saiyan", False)

    prom_poder = calcular_promedio_columna(saiyan, "poder")
    prom_inteligencia = calcular_promedio_columna(saiyan, "inteligencia")
    prom_velocidad = calcular_promedio_columna(saiyan, "velocidad")

    indice_saiyan = (prom_poder + prom_inteligencia + prom_velocidad) / 3
    print(f"Índice de ataque Saiyan: {indice_saiyan:.2f}\n")

    no_saiyan = filtrar_dato_matriz_t(matriz_traspuesta, "raza", "saiyan", True)
    lista_filtrada = []
    indice_poder = mapear_valor("poder")
    indice_int = mapear_valor("inteligencia")
    indice_vel = mapear_valor("velocidad")

    for fila in no_saiyan:
        if (fila[indice_poder] < indice_saiyan and
            fila[indice_int] < indice_saiyan and
            fila[indice_vel] < indice_saiyan):
            lista_filtrada.append(fila)

    print(f"Personajes NO Saiyan con stats por debajo del índice Saiyan:")
    mostrar_lista_filtrada(lista_filtrada)
    print(f"Total: {len(lista_filtrada)} personajes encontrados.")

def ordenar_por_columna(matriz_traspuesta: list[list], columna: str, tipo_orden: str = "DES"):
    """
    Ordena y muestra la matriz según los valores de una columna específica,
    utilizando el método de selección (Selection Sort).

    Args:
        matriz_traspuesta (list[list]): Matriz de personajes.
        columna (str): Columna por la que se realizará el ordenamiento.
        tipo_orden (str, opcional): 'ASC' para ascendente o 'DES' para descendente. Por defecto, 'DES'.

    Returns:
        None
    """
    indice_columna = mapear_valor(columna)
    matriz_ordenada = order_selection(matriz_traspuesta, indice_columna, tipo_orden)
    mostrar_lista_filtrada(matriz_ordenada)

def concatenar_matrices(matriz_concatenada: list[list], matriz_aux: list[list]) -> list[list]:
    """
    Concatena dos matrices sumando los datos de cada fila en orden.

    Args:
        matriz_concatenada (list[list]): Matriz destino que recibirá los datos.
        matriz_aux (list[list]): Matriz auxiliar cuyos datos serán agregados.

    Returns:
        list[list]: Nueva matriz resultante de la concatenación.
    """
    for indice_fila in range(len(matriz_aux)):
        matriz_concatenada[indice_fila] += matriz_aux[indice_fila]
    return matriz_concatenada

def ordenar_personalizado(matriz_traspuesta: list[list]) -> list[list]:
    """
    Ordena la matriz agrupando primero los personajes por raza (A-Z),
    y dentro de cada raza los ordena según poder (descendente).

    Args:
        matriz_traspuesta (list[list]): Matriz de personajes traspuesta (cada fila = personaje)

    Returns:
        list[list]: Matriz ordenada
    """
    indice_raza = mapear_valor("raza")
    indice_poder = mapear_valor("poder")
    lista_razas = []
    for fila in matriz_traspuesta:
        if fila[indice_raza] not in lista_razas:
            lista_razas.append(fila[indice_raza])
    matriz_ordenada = []

    for raza in lista_razas:
        matriz_raza = filtrar_dato_matriz_t(matriz_traspuesta, "raza", raza, False)
        matriz_raza = order_selection(matriz_raza, indice_poder, "DES")
        matriz_ordenada += matriz_raza

    return matriz_ordenada

def ordenar_por_raza(matriz_traspuesta: list[list]) -> list[list]:
    """
    Devuelve una copia de la matriz traspuesta ordenada por raza (A-Z),
    sin modificar la matriz original.

    Args:
        matriz_traspuesta (list[list]): Matriz traspuesta original.

    Returns:
        list[list]: Matriz traspuesta ordenada por raza ASC.
    """
    matriz_personajes = trasponer_matriz(matriz_traspuesta)

    indice_raza = mapear_valor("raza")
    lista_razas = []
    for fila in matriz_personajes:
        if fila[indice_raza] not in lista_razas:
            lista_razas.append(fila[indice_raza])
    lista_razas = ordenar_lista(lista_razas)
    matriz_ordenada = []
    for raza in lista_razas:
        for fila in matriz_personajes:
            if fila[indice_raza] == raza:
                matriz_ordenada.append(fila)
    return trasponer_matriz(matriz_ordenada)

def ordenar_lista(lista: list[str]) -> list[str]:
    """
    Ordena alfabéticamente una lista de cadenas de texto.

    Args:
        lista (list[str]): Lista de cadenas de texto a ordenar.
        
    Returns:
        list[str]: Nueva lista con los elementos ordenados alfabéticamente.
    """
    lista_ordenada = []
    while lista:
        minimo = lista[0]
        for elemento in lista:
            if elemento.lower() < minimo.lower():
                minimo = elemento
        lista_ordenada.append(minimo)
        lista.remove(minimo)
    return lista_ordenada

def promedio_android(matriz_traspuesta:list[list]):
    """
    Calcula y muestra el promedio de inteligencia y poder de los personajes de raza Android.

    Args:
        matriz_traspuesta (list[list]): Matriz de personajes.

    Returns:
        None
    """
    android = filtrar_dato_matriz_t(matriz_traspuesta, "raza", "android", False)
    promedio_inteligencia = calcular_promedio_columna(android, "inteligencia")
    promedio_poder = calcular_promedio_columna(android, "poder")

    print(f"\nPromedios de personajes Android:")
    print(f"- Inteligencia promedio: {promedio_inteligencia:.2f}")
    print(f"- Poder promedio: {promedio_poder:.2f}")


    


    

