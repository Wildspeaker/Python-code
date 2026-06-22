from random import randint

num1 = int(input("Ingrese el primer número del rango: "))
num2 = int(input("Ingrese el segundo número del rango: "))

numero_aleatorio = randint (num1, num2)

ajustado = (numero_aleatorio//3) * 3

if ajustado < num1:
    ajustado = num1

intento_uno = int(input("Intenta adivinar el número: "))

if ajustado == intento_uno:
    print("Felicitaciones, adivinaste correctamente")
else:
    if ajustado < intento_uno:
        print("El número es menor")
    
    intento_dos = int(input("Intenta adivinar el número: "))

    if ajustado == intento_dos:
        print("Felicitaciones, adivinaste correctamente")
    else:
        
        if ajustado < intento_dos:
            print("El número es menor")
        else:
            print ("El número es mayor")

        if ajustado < intento_uno:
            distancia_primer_intento = intento_uno - ajustado
        else:
            distancia_primer_intento = ajustado - intento_uno

        if ajustado < intento_dos:
            distancia_segundo_intento = intento_dos - ajustado
        else:
            distancia_segundo_intento = ajustado - intento_dos