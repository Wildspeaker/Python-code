cantidad = 0
suite = 0
estandar = 0

while cantidad <= 0:
    try:
        cantidad = int(input("Cantidad habitaciones: "))
        if cantidad <= 0:
            print("¡Cantidad inválida! Ingresa un entero positivo para continuar")
        
    except ValueError:
        print("¡Cantidad inválida! Ingresa un entero positivo para continuar")

for i in range (0, cantidad):
    valor = True
    tarifa = -1
    while valor:
        nombre = input("Número de habitación: ")
        valor = False
        if len(nombre) < 6:
            print("El número de habitación debe tener al menos 6 caracteres")
            valor = True
        for caracter in nombre:
            if caracter == " ":
                print("El número de habtitación no debe tener espacios")
                valor = True
    while tarifa < 0:
        try:
            tarifa = int(input("Ingresar tarifa nocturna: "))
            if 90000 >= tarifa >= 0:
                estandar += 1
            elif tarifa > 90000:
                suite += 1
            else:
                print("¡Error tarifario! Ingresa un número entero positivo para la tarifa nocturna.")
        
        except:
            tarifa = -1
            print("¡Error tarifario! Ingresa un número entero positivo para la tarifa nocturna.")

print(f"¡El hotel cuenta con {suite} Suites Ejecutivas y {estandar} Habitaciones Estándar! ¡Check-indisponible!")