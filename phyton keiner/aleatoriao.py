# import random

# # Ejemplos de números aleatorios
# print(random.randint(1, 10))     # Ejemplo: 7
# print(random.random())           # Ejemplo: 0.6524
# print(random.uniform(1, 10))     # Ejemplo: 3.785

# colores = ["rojo", "azul", "verde", "amarillo"]

# print(random.choice(colores))           # Ejemplo: "azul"
# print(random.sample(colores, 2))        # Ejemplo: ["rojo", "verde"]
# random.shuffle(colores)
# print(colores)                          # Ejemplo: ["verde", "amarillo", "rojo", "azul"]

# -------------------------------------------------------------------#
# import random

# opciones = ["piedra", "papel", "tijera"]

# jugador = input("Elige piedra, papel o tijera: ").lower()

# if jugador not in opciones:
#     print("Opción inválida. Debes elegir piedra, papel o tijera.")
# else:
#     computadora = random.choice(opciones)
#     print(f"Tú elegiste: {jugador}")
#     print(f"La computadora eligió: {computadora}")

#     if jugador == computadora:
#         print("Empate.")
#     elif (
#         (jugador == "piedra" and computadora == "tijera")
#         or (jugador == "papel" and computadora == "piedra")
#         or (jugador == "tijera" and computadora == "papel")
#     ):
#         print("¡Ganaste!")
#     else:
#         print("Perdiste.")

# --------------------------------------------------------------------#

import random

intentos = 0
numero_secreto = random.randint(1, 100)

while True:
    jugador = int(input("Adivina el número entre 1 y 100: "))
    intentos += 1
    if jugador < numero_secreto:
        print("Demasiado bajo. Intenta de nuevo.")
    elif jugador > numero_secreto:
        print("Demasiado alto. Intenta de nuevo.")
    else:
        print(
            f"¡Felicidades! Adivinaste el número {numero_secreto} en {intentos} intentos."
        )
        break
