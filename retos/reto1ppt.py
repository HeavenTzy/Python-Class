jugador1 = input("Jugador 1, elige piedra, papel o tijera: ")
jugador2 = input("Jugador 2, elige piedra, papel o tijera: ")

if jugador1 == jugador2:
    print("Es un empate")
elif jugador1 == "piedra":
    if jugador2 == "tijera":
        print("Jugador 1 gana")
    else:
        print("Jugador 2 gana")

elif jugador1 == "papel":
    if jugador2 == "piedra":
        print("Jugador 1 gana")
    else:
        print("Jugador 2 gana")
        
elif jugador1 == "tijera":
    if jugador2 == "papel":
        print("Jugador 1 gana")
    else:
        print("Jugador 2 gana")
else:
    print("Entrada no válida")