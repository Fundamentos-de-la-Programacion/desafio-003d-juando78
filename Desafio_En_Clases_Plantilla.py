# ============================================================

# DESAFIO EN CLASES - Juego de Trivia por rondas con ranking

# FPY1101 - Fundamentos de Programacion

# SOLUCIÓN COMPLETA

# ============================================================



# INVESTIGA (1): el modulo random para elegir preguntas al azar.

import random



# Banco de preguntas precargado: LISTA DE DICCIONARIOS (no lo modifiques)

banco_preguntas = [

    {"pregunta": "Cual es la capital de Chile?", "respuesta": "Santiago"},

    {"pregunta": "Cuanto es 7 por 8?", "respuesta": "56"},

    {"pregunta": "Que palabra clave define una funcion en Python?", "respuesta": "def"},

    {"pregunta": "Cual es el simbolo del resto (modulo) en Python?", "respuesta": "%"},

    {"pregunta": "Que tipo de dato es 3.14?", "respuesta": "float"},

    {"pregunta": "Cuantos colores tiene el arcoiris?", "respuesta": "7"},

    {"pregunta": "Que funcion muestra texto en pantalla en Python?", "respuesta": "print"},

    {"pregunta": "Cual es el oceano que limita con Chile?", "respuesta": "Pacifico"},

]





def mostrar_pregunta(pregunta):



    print(pregunta['pregunta'])





def normalizar(texto):


    return texto.lower().strip()





def es_correcta(respuesta_usuario, respuesta_correcta):



    return normalizar(respuesta_usuario) == normalizar(respuesta_correcta)





def jugar_ronda(jugador, banco, n):



    print(f"\n--- Turno de {jugador} ---")

    puntaje = 0

    



    preguntas_elegidas = random.sample(banco, n)

    

    for pregunta in preguntas_elegidas:

        mostrar_pregunta(pregunta)

        respuesta_usuario = input("Tu respuesta: ")

        

        if es_correcta(respuesta_usuario, pregunta['respuesta']):

            print("¡Correcto!")

            puntaje += 1

        else:

            print(f"Incorrecto. La respuesta era: {pregunta['respuesta']}")

        print("-" * 20)

        

    return puntaje





def mostrar_ranking(jugadores):



    print("\n=== RANKING FINAL ===")

    



    jugadores_ordenados = sorted(jugadores, key=lambda x: x['puntaje'], reverse=True)

    



    for pos, jugador in enumerate(jugadores_ordenados, start=1):



        if jugador['preguntas'] > 0:

            porcentaje = (jugador['puntaje'] / jugador['preguntas']) * 100

        else:

            porcentaje = 0.0

            



        print(f"{pos}. {jugador['nombre']}   {jugador['puntaje']} pts   {porcentaje:.2f}% de aciertos")





def main():

    print("=== JUEGO DE TRIVIA POR RONDAS ===")

    preguntas_por_ronda = 5





    try:

        cantidad_jugadores = int(input("Cuantos jugadores van a jugar? "))

    except ValueError:

        print("Entrada invalida. Se asume 1 jugador.")

        cantidad_jugadores = 1



    jugadores = []

    numero = 1

    while numero <= cantidad_jugadores:

        nombre = input(f"\nNombre del jugador {numero}: ")

        



        puntaje_obtenido = jugar_ronda(nombre, banco_preguntas, preguntas_por_ronda)

        



        jugadores.append({

            'nombre': nombre,

            'puntaje': puntaje_obtenido,

            'preguntas': preguntas_por_ronda

        })

        

        numero = numero + 1



    mostrar_ranking(jugadores)

    print("\nGracias por jugar!")





if __name__ == "__main__":

    main()