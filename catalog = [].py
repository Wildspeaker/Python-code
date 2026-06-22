catalog = []
videogame = {}

menu = """
===== Pixel Store =====
1. Registrar Videojuego
2. Buscar Videojuego
3. Eliminar Videojuego
4. Mostrar Catálogo
5. Salir
"""

def menus():
  print(menu)
  return

while True:
  try:
    menus()
    # print(menu)
    option = int(input("Seleccione una opción: "))
    match option:
      case 1:
        videogame.update({input("Ingrese código"), input("Ingrese nombre")})
        catalog.append(videogame)
        print(catalog)
      case 2:
        pass
      case 3:
        pass
      case 4:
        print(catalog)
        print(videogame)
      case 5:
        print("Programa finalizado")
        break
      case _:
        print("Código no válido")

  except ValueError:
    print("Ingrese una opción válida")