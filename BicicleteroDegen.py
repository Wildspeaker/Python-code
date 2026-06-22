dias_uso = int(input("Ingrese días de uso: "))
identidad = input("¿Es estudiante regular?(S/N) ").upper()

bicicletero = 15000
candado = 9000

if dias_uso >= 20 and identidad == "S":
    bicicletero = bicicletero * 0.75
elif dias_uso >= 20 and identidad == "N":
    bicicletero = bicicletero * 0.85
elif dias_uso >= 10 and identidad == "S":
    bicicletero = bicicletero * 0.75
elif dias_uso >= 10 and identidad == "N":
    bicicletero = bicicletero * 0.92

if identidad == "S":
    candado = candado * 0.9
    if dias_uso >= 15:
        candado = candado / 0.9 * 0.85

print(f"El valor del bicicletero es: {bicicletero}")
print(f"El valor del candado es: {candado}")