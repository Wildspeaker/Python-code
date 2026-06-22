dias_uso = int(input("Ingrese días de uso: "))
identidad = input("¿Es estudiante regular?(S/N) ").upper()

bicicletero = 15000
candado = 9000
total_bicicletero = 15000
total_candado = 9000

if dias_uso >= 20 and identidad == "S":
    total_bicicletero = bicicletero * 0.75
elif dias_uso >= 20 and identidad == "N":
    total_bicicletero = bicicletero * 0.85
elif dias_uso >= 10 and identidad == "S":
    total_bicicletero = bicicletero * 0.75
elif dias_uso >= 10 and identidad == "N":
    total_bicicletero = bicicletero * 0.92


if identidad == "S":
    total_candado = candado * 0.9
    if dias_uso >= 15:
        total_candado = candado * 0.85

print(f"El valor del bicicletero es: {total_bicicletero}")
print(f"El valor del candado es: {total_candado}")

