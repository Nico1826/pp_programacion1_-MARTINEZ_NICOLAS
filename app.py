import os
import funciones as fun
import validaciones as val
from salidas import mostrar_menu
from calculos import *

def aplicacion(lista_nombre_heroes_pp, lista_alias_pp,
                lista_razas_pp, lista_generos_pp,
    	        lista_poderes_pp, lista_inteligencias_pp,
                lista_velocidades_pp):
    corriendo = True
    matriz_personajes = []
    matriz_cargada = False

    while corriendo:
        os.system("Cls")
        mostrar_menu()
        opcion_usuario = val.validar_recursivamente_menu_opciones(1, 22)

        match opcion_usuario:
            case 1:
                matriz_personajes = fun.crear_matriz(lista_nombre_heroes_pp, lista_alias_pp,
                                                    lista_razas_pp, lista_generos_pp,
    	                                            lista_poderes_pp, lista_inteligencias_pp,
                                                    lista_velocidades_pp)
                matriz_cargada = True
                print("Matriz cargada correctamente.")
                print(matriz_personajes)
            case 2:
                if matriz_cargada:
                    fun.agregar_nuevo_personaje(matriz_personajes)
                    matriz_traspuesta = fun.trasponer_matriz(matriz_personajes)
                    fun.formatear_matriz(matriz_traspuesta)
                else:
                    print("Error! Primero inicialice la matriz.")
            case 3:
                if matriz_cargada:
                    existencias = fun.obtener_existencias(matriz_personajes)
                    print(f"Hay {existencias} personajes cargados.")
                else:
                    print("Error! Primero inicialice la matriz.")
            case 4:
                if matriz_cargada:
                    matriz_traspuesta = fun.trasponer_matriz(matriz_personajes)
                    personajes_human = fun.filtrar_dato_matriz_t(matriz_traspuesta, "raza", "human", excluir=False)
                    print(f"Hay {len(personajes_human)} personajes de raza Human.")
                    fun.formatear_matriz(personajes_human)
                else:
                    print("Error! Primero inicialice la matriz.")
            case 5:
                if matriz_cargada:
                    matriz_traspuesta = fun.trasponer_matriz(matriz_personajes)
                    personajes_no_human = fun.filtrar_dato_matriz_t(matriz_traspuesta, "raza", "human", excluir=True)
                    print(f"Hay {len(personajes_no_human)} personajes cuya raza no es Human.")
                    fun.formatear_matriz(personajes_no_human)
                else:
                    print("Error! Primero inicialice la matriz.")
            case 6:
                if matriz_cargada:
                    matriz_traspuesta = fun.trasponer_matriz(matriz_personajes)
                    lista_truncada = fun.mostrar_matriz_truncada(matriz_traspuesta, 15)
                else:
                    print("Error! Primero inicialice la matriz.")
            case 7:
                if matriz_cargada:
                    matriz_traspuesta = fun.trasponer_matriz(matriz_personajes)
                    personajes_saiyan = fun.filtrar_dato_matriz_t(matriz_traspuesta, "raza", "saiyan", excluir=False)
                    print(f"Hay {len(personajes_saiyan)} personajes de raza Saiyan.")
                    fun.formatear_matriz(personajes_saiyan)
                else:
                    print("Error! Primero inicialice la matriz.")
            case 8:
                if matriz_cargada:
                    matriz_traspuesta = fun.trasponer_matriz(matriz_personajes)
                    fun.mostrar_maximo(matriz_traspuesta, "poder")
                else:
                    print("Error! Primero inicialice la matriz.")
            case 9:
                if matriz_cargada:
                    matriz_traspuesta = fun.trasponer_matriz(matriz_personajes)
                    fun.mostrar_maximo(matriz_traspuesta, "inteligencia")
            case 10:
                if matriz_cargada:
                    matriz_traspuesta = fun.trasponer_matriz(matriz_personajes)
                    personajes_menor_velocidad = fun.filtrar_menor_promedio(matriz_traspuesta, "velocidad")
                    print(f"Hay {len(personajes_menor_velocidad)} personajes con velocidad menor o igual al promedio.")
                    fun.formatear_matriz(personajes_menor_velocidad)
                else:
                    print("Error! Primero inicialice la matriz.")
            case 11:
                if matriz_cargada:
                    matriz_traspuesta = fun.trasponer_matriz(matriz_personajes)
                    debiles = fun.filtrar_debiles(matriz_traspuesta)
                    print(f"Personajes cuyo poder no supera el poder de un Saiyan:")
                    fun.mostrar_lista_filtrada(debiles)
                else:
                    print("Error! Primero inicialice la matriz.")
            case 12:
                if matriz_cargada:
                    matriz_traspuesta = fun.trasponer_matriz(matriz_personajes)
                    no_binarios = fun.filtrar_dato_matriz_t(matriz_traspuesta, "genero", "No-Binario", excluir=False)
                    max_velocidad = fun.valor_maximo(no_binarios, "velocidad")
                    no_binarios_mas_veloces = fun.filtrar_por_valor(no_binarios, "velocidad", max_velocidad)
                    print(f"Hay {len(no_binarios_mas_veloces)} personajes no binarios con el maximo de velocidad.")
                    fun.mostrar_maximo(no_binarios, "velocidad")
            case 13:
                if matriz_cargada:
                    matriz_traspuesta = fun.trasponer_matriz(matriz_personajes)
                    fun.promedio_android(matriz_traspuesta)
                else:
                    print("Error! Primero inicialice la matriz.")
            case 14:
                if matriz_cargada:
                    matriz_traspuesta = fun.trasponer_matriz(matriz_personajes)
                    fun.filtrar_kryptonian(matriz_traspuesta)
                else:
                    print("Error! Primero inicialice la matriz.")
            case 15:
                if matriz_cargada:
                    matriz_traspuesta = fun.trasponer_matriz(matriz_personajes)
                    fun.filtrar_saiyan_power(matriz_traspuesta)
                else:
                    print("Error! Primero inicialice la matriz.")
            case 16:
                if matriz_cargada:
                    matriz_traspuesta = fun.trasponer_matriz(matriz_personajes)
                    indice_inteligencia = fun.mapear_valor("inteligencia")
                    matriz_ordenada = fun.order_selection(matriz_traspuesta, indice_inteligencia, "DES")
                    print("Personajes ordenados por inteligencia DESCENDENTE:")
                    fun.formatear_matriz(matriz_ordenada)
                else:
                    print("Error! Primero inicialice la matriz.")
            case 17:
                if matriz_cargada:
                    matriz_traspuesta = fun.trasponer_matriz(matriz_personajes)
                    personajes_no_human = fun.filtrar_dato_matriz_t(matriz_traspuesta, "raza", "Human", excluir=True)
                    indice_inteligencia = fun.mapear_valor("inteligencia")
                    matriz_ordenada = fun.order_selection(personajes_no_human, indice_inteligencia, "ASC")
                    print("Personajes NO Human ordenados por inteligencia ASCENDENTE:")
                    fun.formatear_matriz(matriz_ordenada)
                else:
                    print("Error! Primero inicialice la matriz.")
            case 18:
                if matriz_cargada:
                    matriz_traspuesta = fun.trasponer_matriz(matriz_personajes)
                    no_human = fun.filtrar_dato_matriz_t(matriz_traspuesta, "raza", "Human", excluir=True)
                    indice_poder = fun.mapear_valor("poder")
                    matriz_ordenada = fun.order_selection(no_human, indice_poder, "DES")
                    print("Personajes NO Human ordenados por poder DESCENDENTE:")
                    fun.formatear_matriz(matriz_ordenada)
                else:
                    print("Error! Primero inicialice la matriz.")
            case 19:
                if matriz_cargada:
                    matriz_traspuesta = fun.trasponer_matriz(matriz_personajes)
                    indice_velocidad = fun.mapear_valor("velocidad")
                    matriz_ordenada = fun.order_selection(matriz_traspuesta, indice_velocidad, "ASC")
                    fun.formatear_matriz(matriz_ordenada)
                else:
                    print("Error! Primero inicialice la matriz.")
            case 20:
                if matriz_cargada:
                    matriz_traspuesta = fun.trasponer_matriz(matriz_personajes)
                    fun.ordenar_personalizado(matriz_traspuesta)
                else:
                    print("Error! Primero inicialice la matriz.")
            case 21:
                if matriz_cargada:
                    matriz_ordenada_por_raza = fun.ordenar_por_raza(matriz_traspuesta)
                    fun.formatear_matriz(matriz_ordenada_por_raza)
                else:
                    print("Error! Primero inicialice la matriz.")
            case 22:
                print("Gracias por usar la aplicación. ¡Hasta luego!")
                corriendo = False

        os.system("Pause")
    