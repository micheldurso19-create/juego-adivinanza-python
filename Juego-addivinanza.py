

import random

numero_secreto = random.randint(1, 100)
Cantidad_intentos = 0
Cantidad_Max_intetentos =5
adivinado = False

print("Bienvenido al juego de adivinar el número secreto")

while not adivinado and Cantidad_intentos < Cantidad_Max_intetentos:
    entrada = input("Introduce un número del 1 al 99:  ")
    numero = int(entrada)

    if numero == numero_secreto:
        print("¡Felicidades, has adivinado!")
        adivinado = True
    elif numero < numero_secreto:
        print("El número secreto es mayor al ingresado")
    else:
        print("El número secreto es menor al ingresado")

        Cantidad_intentos +=1 


        if not Cantidad_intentos < Cantidad_Max_intetentos:
            print("game over")