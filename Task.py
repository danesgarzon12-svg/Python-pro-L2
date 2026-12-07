import random

numero_secreto = random.randint(1, 20)

print("¡Adivina el número del 1 al 20!")

for intento in range(1, 6):
    print("Intento", intento)
    numero_usuario = int(input("Ingresa un numero: "))

    if numero_usuario == numero_secreto:
        print("¡Felicidades! Adivinaste el numero.")
        break

    elif numero_usuario < numero_secreto:
        print("El numero secreto es mayor.")

    else:
        print("El numero secreto es menor.")

else:
    print("No quedan mas intentos.")
    print("El numero secreto era:", numero_secreto)
