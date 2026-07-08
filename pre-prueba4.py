colection = []

def showMenu():
    menu = """
========== MENÚ PRINCIPAL ==========
1. Agregar vehículo
2. Buscar vehículo
3. Eliminar vehículo
4. Actualizar disponibilidad
5. Mostrar vehículos
6. Salir
=====================================
"""
    print(menu)
    return

def optionReturn():
    try:
        option = int(input("Seleccione una opción: "))
        return option
    except ValueError:
        return

def validadorModelo(modelToValidate):
    if modelToValidate == None or not modelToValidate.strip():
        return False
    else:
        return True

def validadorAnio(anioToValidate):
    try:
        anioToValidate = int(anioToValidate)
        if anioToValidate <= 1900:
            return False
        else:
            return True
    except Exception:
        return False
    
def validadorPrecio(priceToValidate):
    try:
        priceToValidate = float(priceToValidate)
        if priceToValidate <= 0:
            return False
        else:
            return True
    except Exception:
        return False

def addAuto(listaAutos):
    model = input("Ingrese el modelo del vehículo: ")
    if not validadorModelo(model):
        print("Modelo no válido")
        return
    year = input("Ingrese el año del vehículo: ")
    if not validadorAnio(year):
        print("Año no válido")
        return
    price = input("Ingrese el precio del vehículo: ")
    if not validadorPrecio(price):
        print("Precio no válido")
        return    
    
    auto = {
        "modelo":model,
        "anio":int(year),
        "precio":float(price),
        "disponible":False
    }
    listaAutos.append(auto)
    return

def searchAuto(recorrerColection, recorrerModelo):
    for index in range(len(recorrerColection)):
        if recorrerColection[index]["modelo"] == recorrerModelo:
            return index
    return -1

def updateDispo(recorrerColectionAgain):
    for index in range(len(recorrerColectionAgain)):
        if recorrerColectionAgain[index]["anio"] >= 2020:
            recorrerColectionAgain[index]["disponible"] = True
    return

def showColection(recorrerColectionAgainAgain):
    updateDispo(recorrerColectionAgainAgain)
    print("=== LISTA DE VEHICULOS ===")
    print(" ")
    for index in range(len(recorrerColectionAgainAgain)):
        print(f"Modelo: {recorrerColectionAgainAgain[index]["modelo"]}")
        print(f"Año: {recorrerColectionAgainAgain[index]["anio"]}")
        print(f"Precio: {recorrerColectionAgainAgain[index]["precio"]}")
        if recorrerColectionAgainAgain[index]["disponible"]:
            print("Estado: DISPONIBLE")
        else:
            print("Estado: NO DISPONIBLE")
        print("********************************************")
    return

while True:
    showMenu()
    match optionReturn():
        case 1:
            addAuto(colection)
        case 2:
            busquedaModelo = input("Ingrese un modelo: ")
            searchResult = searchAuto(colection, busquedaModelo)
            if searchResult != -1:
                print(searchResult)
                print(colection[searchResult])
            else:
                print(f"El vehículo {busquedaModelo} no se encuentra registrado.")
        case 3:
            busquedaModelo = input("Ingrese un modelo: ")
            searchResult = searchAuto(colection, busquedaModelo)
            if searchResult != -1:
                colection.pop(searchResult)
            else:
                print(f"El vehículo {busquedaModelo} no se encuentra registrado.")
        case 4:
            updateDispo(colection)
        case 5:
            showColection(colection)
        case 6:
            print("“Gracias por usar el sistema. Vuelva Pronto”")
            break
        case _:
            print("Selecciones una opción válida")