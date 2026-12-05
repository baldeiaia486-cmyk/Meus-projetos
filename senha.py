import random, string

letras = string.ascii_letters
numeros = string.digits
simbolos = "!@#$%&*"

todas = letras + numeros + simbolos
senha = "".join(random.choice(todas) for i in range(12))
print("Tua senha forte é:", senha)
print("Guarda bem!")
