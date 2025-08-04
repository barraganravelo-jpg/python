# import csv

# # Abrir el archivo CSV
# with open("preguntas.csv", "r") as archivo:
#         lector = csv.reader(archivo)
#         for fila in lector:
#          print(lector)  # Imprime cada fila como una lista
# ------------------------------------------------------------------------#
# import csv

# # Leer un CSV con encabezados
# with open("preguntas.csv", "r") as archivo:
#     lector = csv.DictReader(archivo)
#     for fila in lector:
#         print(fila)  # Imprime cada fila como un diccionario


# ----------------------------------------------------------------------------#

# import csv

# respuestas = {}

# with open("preguntas.csv", "r") as archivo:
#     lector = csv.DictReader(archivo)
#     for fila in lector:
#         respuestas[fila["preguntas"]] = fila["respuestas"]
#         # Imprime cada fila como un diccionario


# def responder_pregunta(pregunta):
#     if pregunta in respuestas:
#         return respuestas[pregunta]
#     else:
#         return "Lo siento, no tengo una respuesta para esa pregunta."


# while True:
#     pregunta = input("Ingrese una pregunta: ")
#     if pregunta.lower() == "salir":
#         print("Saliendo del programa.")
#         break
#     respuesta = responder_pregunta(pregunta)
#     print(respuesta)

# -------------------------------------------------------------#

# import csv

# with open("preguntas.csv", "r") as archivo:
#     escritor = csv.writer(archivo)
#     preguntas = input("Ingrese una pregunta: ")
#     respuestas = input("Ingrese una respuesta: ")
#     escritor.writerow([preguntas, respuestas])

#--------------------------------------------------------------#


# import csv

# with open("salida.csv", "a",newline ="") as archivo:
#     escritor = csv.writer(archivo)
#     preguntas = input("Ingrese una pregunta: ")
#     respuestas = input("Ingrese una respuesta: ")
#     escritor.writerow([preguntas, respuestas])


#--------------------------------------------------------------#

