pokemon = {
    "Pikachu": ["Impactrueno", "Ataque Rápido"],
    "Charmander": ["Ascuas", "Arañazo"],
    "Squirtle": ["Pistola Agua", "Placaje"]
    }

def addMove(otraCreatura, movimiento):
    try:
        pokemon[otraCreatura].append(movimiento)
    except Exception:
        print("No encontrado")
    return

def showMoves(laCreatura):
    try:
        moves = pokemon[laCreatura]
        for move in moves:
            print(f"- {move}")
    except Exception:
        print("No encontrado")
    return

def pokedex():
    for poke in pokemon:
        print(poke)
        showMoves(poke)
        print(" ")    
    return

def countMoves(creaturaMoveCount):
    try:
        print(f"El pokémon tiene {len(pokemon[creaturaMoveCount])} movimientos")
    except Exception:
        print("No encontrado")
    return

def addPokemon(poke):
    try:
        pokemon[poke]
        print("El pokémon ya se encuentra resgistrado")
    except Exception:
        move = input("Movimiento a agregar: ")
        pokemon[poke] = [move]
        print(f'"{poke}": ["{move}"]')
    return

def delMove(poke):
    try:
        lista = pokemon[poke]
        move = input("Movimiento a eliminar: ")
        if move in pokemon[poke]:
            lista.remove(move)
            print("El movimiento fue olvidado")
        else:
            print("El pokémon no conoce ese movimiento")
    except Exception:
        print("El pokémon no se encuentra resgistrado")
    return

def showMenu():
    menu = """
=== Oak's Pokédex ===
1. Mostrar Pokédex
2. Agregar Movimiento
3. Mostrar Movimientos
4. Contar Movimientos
5. Agregar Nuevo Pokémon
6. Eliminar Movimiento
7. Salir
"""
    while True:
        print(menu)
        try:
            option = int(input("Seleccione una opción: "))
            match option:
                case 1:
                    pokedex()
                case 2:
                    poke = input("Seleccione un pokémon: ")
                    move = input("Movimiento a agregar: ")
                    addMove(poke, move)
                case 3:
                    poke = input("Seleccione un pokémon: ")
                    showMoves(poke)
                case 4:
                    movesCant = input("Seleccione un pokémon: ")
                    countMoves(movesCant)
                case 5:
                    poke = input("Pokémon a agregar: ")
                    addPokemon(poke)
                case 6:
                    poke = input("Seleccione un pokémon: ")
                    delMove(poke)
                case _:
                    print("Proceso terminado")
                    break

        except ValueError:
            print("Error")

    return
showMenu()