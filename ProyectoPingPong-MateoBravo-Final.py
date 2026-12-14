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

import turtle
import time

puntosJugadorUno = 0
puntosJugadorDos = 0
puntosParaGanar = 10

#=================================================================================================
# TUPLAS: DATOS QUE NO CAMBIAN DURANTE EL JUEGO (TAMAÑO DE LA CANCHA Y COLORES)

tamanoCancha = (800, 600)
colores = ("cyan", "orange", "white")

#=================================================================================================
# DICCIONARIO: TECLAS DE CADA JUGADOR (CLAVE = MOVIMIENTO, VALOR = TECLA)

controles = {
    "unoArriba": "w",
    "unoAbajo": "s",
    "dosArriba": "i",
    "dosAbajo": "k"
}

#=================================================================================================
# SE CREA LA VENTANA DEL JUEGO (CANCHA)

ventana = turtle.Screen()
ventana.title("PING PONG ATARI - MATEO BRAVO")
ventana.bgcolor("black")
ventana.setup(width=tamanoCancha[0], height=tamanoCancha[1])
ventana.tracer(0)

#=================================================================================================
# SE CREA LA PALETA DEL JUGADOR 1 (IZQUIERDA)

paletaUno = turtle.Turtle()
paletaUno.shape("square")
paletaUno.color(colores[0])
paletaUno.shapesize(stretch_wid=5, stretch_len=1)
paletaUno.penup()
paletaUno.goto(-350, 0)

#=================================================================================================
# SE CREA LA PALETA DEL JUGADOR 2 (DERECHA)

paletaDos = turtle.Turtle()
paletaDos.shape("square")
paletaDos.color(colores[1])
paletaDos.shapesize(stretch_wid=5, stretch_len=1)
paletaDos.penup()
paletaDos.goto(350, 0)

#=================================================================================================
# SE CREA LA PELOTA

pelota = turtle.Turtle()
pelota.shape("circle")
pelota.color(colores[2])
pelota.penup()
pelota.goto(0, 0)
velocidadX = 3
velocidadY = 3

#=================================================================================================
# SE CREA EL MARCADOR EN PANTALLA

marcador = turtle.Turtle()
marcador.color(colores[2])
marcador.penup()
marcador.hideturtle()
marcador.goto(0, 260)
marcador.write("Jugador Uno: 0  |  Jugador Dos: 0", align="center", font=("Courier", 20, "normal"))

#=================================================================================================
# FUNCIONES PARA MOVER LAS PALETAS (SE EJECUTAN AL PRESIONAR LAS TECLAS)

def jugadorUnoArriba():
    if paletaUno.ycor() < 250:
        paletaUno.sety(paletaUno.ycor() + 25)

def jugadorUnoAbajo():
    if paletaUno.ycor() > -250:
        paletaUno.sety(paletaUno.ycor() - 25)

def jugadorDosArriba():
    if paletaDos.ycor() < 250:
        paletaDos.sety(paletaDos.ycor() + 25)

def jugadorDosAbajo():
    if paletaDos.ycor() > -250:
        paletaDos.sety(paletaDos.ycor() - 25)

#=================================================================================================
# SE CONECTAN LAS TECLAS DEL DICCIONARIO CON LAS FUNCIONES

ventana.listen()
ventana.onkeypress(jugadorUnoArriba, controles["unoArriba"])
ventana.onkeypress(jugadorUnoAbajo, controles["unoAbajo"])
ventana.onkeypress(jugadorDosArriba, controles["dosArriba"])
ventana.onkeypress(jugadorDosAbajo, controles["dosAbajo"])

#=================================================================================================
#Bucle principal del juego, se ejecuta mientras ninguno de los jugadores haya alcanzado los puntos necesarios para ganar.

while puntosJugadorUno < puntosParaGanar and puntosJugadorDos < puntosParaGanar:
    print()
    print("Nueva ronda")
    print("Marcador Jugador Uno:", puntosJugadorUno, "Puntos Jugador Dos:", puntosJugadorDos)

    #=================================================================================================
    # LA PELOTA EMPIEZA EN EL CENTRO Y SE MUEVE HASTA QUE ALGUIEN ANOTE

    pelota.goto(0, 0)
    pelotaEnJuego = True

    while pelotaEnJuego == True:
        ventana.update()

        # SE MUEVE LA PELOTA
        pelota.setx(pelota.xcor() + velocidadX)
        pelota.sety(pelota.ycor() + velocidadY)

        # REBOTE EN EL BORDE DE ARRIBA Y DE ABAJO
        if pelota.ycor() > 290 or pelota.ycor() < -290:
            velocidadY = velocidadY * -1

        # REBOTE EN LA PALETA DEL JUGADOR 2 (LA PELOTA SE ACELERA)
        if pelota.xcor() > 340 and velocidadX > 0:
            if pelota.ycor() < paletaDos.ycor() + 50 and pelota.ycor() > paletaDos.ycor() - 50:
                velocidadX = (velocidadX + 0.5) * -1

        # REBOTE EN LA PALETA DEL JUGADOR 1 (LA PELOTA SE ACELERA)
        if pelota.xcor() < -340 and velocidadX < 0:
            if pelota.ycor() < paletaUno.ycor() + 50 and pelota.ycor() > paletaUno.ycor() - 50:
                velocidadX = (velocidadX - 0.5) * -1

        # LA PELOTA SALE POR LA DERECHA: PUNTO PARA EL JUGADOR 1
        if pelota.xcor() > 390:
            puntosJugadorUno = puntosJugadorUno + 1
            print("Punto para el Jugador Uno")
            velocidadX = -3
            pelotaEnJuego = False

        # LA PELOTA SALE POR LA IZQUIERDA: PUNTO PARA EL JUGADOR 2
        if pelota.xcor() < -390:
            puntosJugadorDos = puntosJugadorDos + 1
            print("Punto para el Jugador Dos")
            velocidadX = 3
            pelotaEnJuego = False

        # PAUSA CORTA PARA QUE LA PELOTA NO VAYA DEMASIADO RÁPIDO
        time.sleep(0.01)

    #=================================================================================================
    # SE ACTUALIZA EL MARCADOR EN PANTALLA

    marcador.clear()
    marcador.write("Jugador Uno: " + str(puntosJugadorUno) + "  |  Jugador Dos: " + str(puntosJugadorDos), align="center", font=("Courier", 20, "normal"))


#=============================================
#FIN DEL JUEGO
#=============================================

marcador.goto(0, 0)
if puntosJugadorUno == puntosParaGanar:
    print("GANADOR: JUGADOR UNO")
    marcador.write("GANADOR: JUGADOR UNO", align="center", font=("Courier", 30, "bold"))
else:
    print("GANADOR: JUGADOR DOS")
    marcador.write("GANADOR: JUGADOR DOS", align="center", font=("Courier", 30, "bold"))

print("Marcador Final Jugador Uno:", puntosJugadorUno, "Puntos Jugador Dos:", puntosJugadorDos)
ventana.mainloop()
