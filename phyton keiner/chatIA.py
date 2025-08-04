import csv
import google.generativeai as genai

genai.configure(api_key="AIzaSyAKjqSSKxfcX0efwB0i38L_PyuMwOnj1Ys")

respuestas = {}

with open("preguntas.csv", "r", encoding="utf-8") as archivo:
    lector = csv.DictReader(archivo)
    for fila in lector:
        respuestas[fila["preguntas"].lower()] = fila["respuestas"]

modelo = genai.GenerativeModel("gemini-2.0-flash")


def agregar_pregunta(mensaje):
    with open("salida.csv", "a", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow([mensaje, ""])


def obtener_respuesta(mensaje):
    mensaje = mensaje.lower()
    if mensaje in respuestas:
        return respuestas[mensaje]
    else:
        agregar_pregunta(mensaje)
        respuesta_gemini = modelo.generate_content(mensaje)
        return respuesta_gemini.text.strip()


while True:
    usuario = input("Tú: ")
    if usuario.lower() == "salir":
        break
    respuesta = obtener_respuesta(usuario)
    print("Chatbot:", respuesta)
