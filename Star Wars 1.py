saldo = 100000
option = 0

while option != 4:

    try:
        print(" ")
        print("BANCO IMPERIAL GALÁCTICO".center(50, " "))
        print("TERMINAL FINANCIAERA IMPERIAL".center(50, " "))
        print(" ")
        print("1. Consultar créditos")
        print("2. Depositar créditos")
        print("3. Retirar créditos")
        print("4. Salir")
        option = int(input("Seleccione su opción: "))
        print(" ")

        if option == 1:
            print(f"Saldo actual: {saldo}")
        
        elif option == 2:
            depos = 0
            while depos == 0:
                try:
                    depos = int(input("Ingrese cantidad a depositar: "))
                    if depos >= 0:
                        saldo += depos
                        print(" ")
                        print("Depósito realizado exitosamente.")
                        print(f"Nuevo saldo: {saldo} ")
                except ValueError:
                    print(" ")
                    print("Ingrese una opción válida")
                    
        elif option == 3:
            withdraw = 0
            while withdraw == 0:
                try:
                    withdraw = int(input("Ingrese cantidad a retirar: "))
                    if withdraw <= saldo:
                        saldo = saldo - withdraw
                        print(" ")
                        print("Retiro realizado exitosamente.")
                        print(f"Nuevo saldo: {saldo} ")
                    else:
                        print(" ")
                        print("El retiro excede su saldo")
                        print("")
                except ValueError:
                    print(" ")
                    print("Ingrese una opción válida")
                    
    except ValueError:
        print(" ")
        print("Ingrese una opción válida")