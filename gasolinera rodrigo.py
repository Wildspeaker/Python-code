menu = """
=== MENU PRINCIPAL ===
Ver combustible disponible,
Cargar combustible a vehículos,
Rebastecer tanque principal,
Registro de consumo,
Salir,

"""

litTot = 1000
litCal = 0
contadorLit = 0

while True:
  print(menu)
  try:
    menustat = int(input("Ingrese la opción deseada: "))
  except ValueError:
    print("Error : Valor no entero")
  match menustat:
    case 1:
      print(f"Cantidad de combustible disponible: {litTot - litCal}")
    case 2:
      carg = int(input("¿Cuanto desea cargar? : "))
      if litTot >= carg > 0:
        litCal += carg
        for i in range(carg):
          print(f"Cargando litro {i+1} de {carg}")
          contadorLit +=1
        print("Carga completada con exito")
    case 3:
        if litCal > 0:
            reb = int(input("¿Cuanto va a reabastecer? : "))
            if litCal >= reb > 0:
                litCal -= reb
                print(f"Cantidad actual de litros : {litTot - litCal}")
            else:
              print("Supera la carga del tanque principal")
        else:
           print("Tanque lleno!!")
    case 4:
      print(f"Se han consumido {contadorLit} litros")

    case 5:
      break
      print("Gracias por utilizar el sistema de EnergyMax.")


    case _:
      print("Valor no valido")