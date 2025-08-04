#clase 1 parte 3

lista = ["Python", "es", "genial"]
print(" ".join(lista))  # "Python es genial"


texto = "Aprender Python"
print(texto.find("Python"))  # 9
print(texto.find("Java"))    # -1


texto = "banana banana banana"
print(texto.count("banana"))  # 3


texto = "Hola, mundo"
print(texto.startswith("Hola"))  # True
print(texto.startswith("Mundo"))  # False
print(texto.endswith("mundo"))  # True
print(texto.endswith("Hola"))  # False

texto = "12345"
print(texto.isdigit())  # True
print("123a".isdigit())  # False

texto = "Python"
print(texto.isalpha())  # True
print("Python3".isalpha())  # False

#texto = "Python"
#print(texto.is lo que estab buscando())  
#print("Python3".is lo que estas byuscando())  


texto = "bienvenidos a python"
print(texto.title())  # "Bienvenidos A Python"