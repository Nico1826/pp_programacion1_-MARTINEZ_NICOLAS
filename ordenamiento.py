
def order_selection(matriz: list[list], indice_a_ordenar: int, tipo_orden: str) -> list[list]:
    """
    Ordena una matriz utilizando el método Selection Sort en base a una columna específica.

    El ordenamiento se realiza por columnas, es decir, se comparan los valores de una columna
    determinada y se intercambian las filas completas para mantener la coherencia de los datos.

    Args:
        matriz (list[list]): Matriz con los datos a ordenar.
        indice_a_ordenar (int): Indice de la columna por la que se desea ordenar (por ejemplo, el índice de "poder").
        tipo_orden (str): Tipo de ordenamiento a aplicar.  
            - "ASC" - Ascendente.  
            - "DES" - Descendente.

    Returns:
        list[list]: La misma matriz recibida, ordenada según el criterio indicado.
    
    """
    for indice_col in range(len(matriz) - 1):
        indice_elem_menor = indice_col

        for indice_sig_col in range(indice_col + 1, len(matriz)):
            val_extremo = int(matriz[indice_elem_menor][indice_a_ordenar])
            val_actual = int(matriz[indice_sig_col][indice_a_ordenar])

            if (tipo_orden == 'ASC' and val_actual < val_extremo) or \
               (tipo_orden == 'DES' and val_actual > val_extremo):
                indice_elem_menor = indice_sig_col

        if indice_elem_menor != indice_col:
            for indice_fila in range(len(matriz[0])):
                aux = matriz[indice_col][indice_fila]
                matriz[indice_col][indice_fila] = matriz[indice_elem_menor][indice_fila]
                matriz[indice_elem_menor][indice_fila] = aux

    return matriz

