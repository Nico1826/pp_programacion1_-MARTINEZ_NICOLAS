
def validar_recursivamente_menu_opciones(minimo: int, maximo: int) -> int:
    """
    Valida recursivamente las opciones ingresadas por consola.

    Args:
        minimo (int): Primera opcion del menu.
        maximo (int): Ultima opcion del menu.

    Returns:
        numero_str (int): Devuelve la opcion ingresada, casteada previamente a int.
    """
    numero_str = input(f"Ingrese una opción del menú [{minimo}-{maximo}]: ")

    if not numero_str.isdigit() or not (minimo <= int(numero_str) <= maximo) :
        mensaje = 'ERROR: Debe ingresar una opcion valida.'
        print(mensaje)
        numero_str = validar_recursivamente_menu_opciones(minimo, maximo)
    
    numero_str = int(numero_str)

    return numero_str

def validar_texto(dato_a_validar: str) -> str:
    """
    Solicita al usuario que ingrese un texto no vacio y lo valida.

    Esta función pedira al usuario que ingrese un valor correspondiente a "dato_a_validar".
    Si el usuario ingresa un texto vacío, se mostrará un mensaje de error y se volverá
    a solicitar la entrada hasta que se ingrese un valor válido.

    Args:
        dato_a_validar (str): Nombre o descripción del dato que se solicita al usuario.

    Returns:
        str: Texto ingresado por el usuario que no está vacío.
    """
    texto = input(f"Ingrese un {dato_a_validar}: ")

    if texto == "":
        print("Error. El dato ingresado no es valido.")
        texto = validar_texto(dato_a_validar)

    return texto

def validar_numero(num_min: int, num_max: int, nombre_dato: int) -> int:
    """
    Solicita al usuario que ingrese un número entero dentro de un rango específico y lo valida.

    Esta función pedirá al usuario que ingrese un número correspondiente a `nombre_dato`.
    Si el número ingresado no es un entero o no se encuentra dentro del rango [num_min, num_max],
    se mostrará un mensaje de error y se volverá a solicitar la entrada hasta que se ingrese un valor válido.

    Args:
        num_min (int): Valor mínimo permitido.
        num_max (int): Valor máximo permitido.
        nombre_dato (int): Nombre o descripción del dato que se solicita al usuario.

    Returns:
        int: Número entero ingresado por el usuario dentro del rango especificado.
    """
    dato_a_validar = input(f"Ingrese {nombre_dato} entre {num_min} y {num_max}: ")
    
    if not dato_a_validar.isdigit() or not (num_min <= int(dato_a_validar) <= num_max):
        print(f"Error. {nombre_dato} debe estar entre {num_min} y {num_max}.")
        dato_a_validar = validar_numero(num_min, num_max, nombre_dato)
    
    return int(dato_a_validar)




