def suma(num1, num2):
    total = num1 + num2
    return total

def resta(num1, num2):
    totalResta = 0
    if num1 > num2:
        totalResta = num1 - num2
    else:
        totalResta = num2 - num1
    return totalResta

def completarLista(num1, num2, dick2):
    if num1 < num2:
        for valor in range(num1, num2 +1):
            dick2["lista"].append(valor)
    else:
        for valor in range(num1, num2 -1, -1):
            dick2["lista"].append(valor)
    return

def crearDiccionario():
    dick = {}
    dick["lista"] = []
    # dick["inputs"] = [int(input("Num 1: ")), int(input("Num 2: "))]
    dick["inputs"] = []
    dick["inputs"].append(int(input("Num 1: ")))
    dick["inputs"].append(int(input("Num 2: ")))

    valorLista1 = suma(dick["inputs"][0], dick["inputs"][1])
    valorLista2 = resta(dick["inputs"][0], dick["inputs"][1]) 
    completarLista(valorLista1, valorLista2, dick)
    dick["lista"].sort()
    # print(dick)
    for llave in dick:
        print(f"La {llave} contiene: {dick[llave]}")
    return dick

def weaGrande():
    listaGrande = []
    cantDiccionarios = int(input("Ingrese cantidad de diccionarios: "))
    for colun in range(cantDiccionarios):
        listaGrande.append(crearDiccionario())
    print(listaGrande)
    return

weaGrande()