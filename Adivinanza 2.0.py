from random import randint

num1 = int(input("Ingrese el primer número: "))
num2 = int(input("ingrese el segundo número: "))

numero = randint(num1, num2)

ajustado = (numero // 3) * 3

if ajustado < num1:
    ajustado = num1
else:
    num1 = num1

intento1 = int(input("Adivine el número (primer intento): "))

if intento1 == ajustado:
    print("Adivinaste correctamente")
else:
    print("Incorrecto")
    intento2 = int(input("Adivine el número (segundo intento): "))
    
    if intento2 == ajustado:
        print("Adivinaste correctamente")
    else:
        diferencia_intento1 = 0
        diferencia_intento2 = 0
    
        if ajustado > intento1:
            diferencia_intento1 = ajustado - intento1
        else:
            diferencia_intento1 = intento1 - ajustado
    
        if ajustado > intento2:
            diferencia_intento2 = ajustado - intento2
        else:
            diferencia_intento2 = intento2 - ajustado

        if diferencia_intento1 > diferencia_intento2:
            print("Incorrecto. Pista: El segundo intento estuvo más cerca")
        elif diferencia_intento1 < diferencia_intento2:
            print("Incorrecto. Pista: El primer intento estuvo más cerca")
        else:
            print("Incorrecto. Pista: Ambos intentos estan igual de cerca")

        intento3 = int(input("Adivine el número (último intento): "))

        if intento3 == ajustado:
            print("Adivinaste correctamente")
        else:
            print("Perdiste")


