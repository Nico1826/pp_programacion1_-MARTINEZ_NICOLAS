from funciones import *

def calcular_promedio_columna(matriz_traspuesta: list[list], columna: str) -> float:
    """
    Calcula el promedio numérico de una columna de la matriz.

    Args:
        matriz_traspuesta (list[list]): Matriz con los datos.
        columna (str): Columna numérica sobre la que se calculará el promedio.

    Returns:
        float: Valor promedio de la columna seleccionada.
    """
    from funciones import mapear_valor
    indice = mapear_valor(columna)
    suma = 0
    contador = 0

    for fila in matriz_traspuesta:
        suma += fila[indice]
        contador += 1

    if contador > 0:
        promedio = suma / contador
    else:
        promedio = 0
    
    return promedio

