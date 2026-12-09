#=======================================================================================
#PROYECTO AUTÓNOMO 2 - MATEO BRAVO
#=======================================================================================


#=============================================
#INICIO DEL JUEGO
#=============================================
print("PING PONG AUTÓNOMO 2 - MATEO BRAVO")

#=================================================================================================
# SE VALIDAN LOS CONTROLES DE MOVIMIENTO DEL JUGADOR 1 (TECLAS W o S)

JugadorUno = input("Jugador Uno Aplaste W o S para Ingresar: ")
while JugadorUno != "W" and JugadorUno != "w" and JugadorUno != "S" and JugadorUno != "s":
    print("VUELVA A INTENTAR")
    JugadorUno = input("Jugador Uno Aplaste W o S para Ingresar: ")
print("Bienvenido Jugador Uno")

#=================================================================================================
# SE VALIDAN LOS CONTROLES DE MOVIMIENTO DEL JUGADOR 2 (TECLAS I o K)

JugadorDos = input("Jugador Dos Aplaste I o K para Ingresar: ")
while JugadorDos != "I" and JugadorDos != "i" and JugadorDos != "K" and JugadorDos != "k":
    print("VUELVA A INTENTAR")
    JugadorDos = input("Jugador Dos Aplaste I o K para Ingresar: ")
print("Bienvenido Jugador Dos")



#=============================================
#FUNCIONALIDADES PRINCIPALES DEL SOFTWARE
#=============================================

puntosJugadorUno = 0
puntosJugadorDos = 0
puntosParaGanar = 10

#=================================================================================================
#Bucle principal del juego, se ejecuta mientras ninguno de los jugadores haya alcanzado los puntos necesarios para ganar.

while puntosJugadorUno < puntosParaGanar and puntosJugadorDos < puntosParaGanar:
    print()
    print("Nueva ronda")
    print("Marcador Jugador Uno:", puntosJugadorUno, "Puntos Jugador Dos:", puntosJugadorDos)
