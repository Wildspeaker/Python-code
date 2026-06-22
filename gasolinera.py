option = 0
combustible = 1000
registro = 0

while option != 5:

    try:
        print("=== MENU PRINCIPAL ===")
        print("1. Ver combustible disponible")
        print("2. Cargar combustible a vehículos")
        print("3. Reabastecer tanque principal")
        print("4. Registro de consumo")
        print("5. Salir")
        print(" ")
        option = int(input("Seleccione una opción: "))
        print(" ")

        if option == 1:
            print(f"La estación tiene {combustible} litros disponibles")
            print(" ")

        elif option == 2:
            carga = int(input("¿Cuántos litros desea cargar?: "))
            print(" ")
            if carga > combustible:
                print("La cantidad excede el total de la reserva")
                print(" ")
            elif carga <= 0:
                print("La cantidad debe ser mayor a 0")
                print(" ")
            else:
                for i in range (1, carga + 1):
                    print(f"Litro {i} de {carga}")
                print(" ")    
                combustible -= carga
                registro += carga
        
        elif option == 3:
            recarga = int(input("¿Cuántos litros quiere recargar?: "))
            print(" ")
            if recarga + combustible > 1000:
                print("La cantidad excede la capacidad máxima")
                print(f"Actualmente hay {combustible}/1000 litros")
                print(" ")
            elif recarga <= 0:
                print("La cantidad debe ser mayor a 0")
                print(" ")
            else:
                combustible += recarga
                registro -= recarga

        elif option == 4:
            print(f"Litros consumidos durante la sesión: {registro}")
            print(" ")

    
    except ValueError:
        print(" ")
        print("Ingrese una opción válida")
        print(" ")

print("Gracias por utilizar el sistema de EnergyMax")