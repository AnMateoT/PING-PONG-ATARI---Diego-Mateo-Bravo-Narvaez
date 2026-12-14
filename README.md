[README.md](https://github.com/user-attachments/files/36302017/README.md)
# PING PONG ATARI - MATEO BRAVO

## PROYECTO INTEGRADOR - LÓGICA DE PROGRAMACIÓN

**Nombre del proyecto:** El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas

**Integrante:** Diego Mateo Bravo Narváez

**Carrera:** Ingeniería en Software, primer semestre, UIDE

**Fecha:** 13 de diciembre de 2026

---

## OBJETIVO DEL PROGRAMA

Mi objetivo fue crear en Python mi propia versión del Ping Pong de Atari, uno de los primeros videojuegos de la historia (1972). Elegí este juego porque con reglas muy simples logró que dos personas compitieran frente a una misma pantalla, y así empezó la industria de los videojuegos que conocemos hoy. En este proyecto apliqué lo que aprendí en las cuatro unidades de la materia.

---

## ¿CÓMO FUNCIONA?

1. Al ejecutar el programa, en la consola cada jugador debe aplastar una de sus teclas para ingresar:
   - Jugador Uno: **W** o **S**
   - Jugador Dos: **I** o **K**
   - Si se equivoca, el programa dice **"VUELVA A INTENTAR"**.
2. Después se abre una ventana con la cancha, las dos paletas, la pelota y el marcador.
3. Cada jugador mueve su paleta:
   - Jugador Uno (izquierda, celeste): **W** sube y **S** baja.
   - Jugador Dos (derecha, naranja): **I** sube y **K** baja.
4. La pelota rebota en los bordes de arriba y de abajo, y también en las paletas. Cada vez que toca una paleta va un poco más rápido.
5. Si la pelota pasa la paleta de un jugador, el punto es para el otro.
6. Gana el primero que llegue a **10 puntos**.

---

## FUNCIONALIDADES

- Validación de las teclas de cada jugador.
- Ventana de juego con cancha, paletas, pelota y marcador.
- Movimiento de las paletas sin que se salgan de la cancha.
- Rebote de la pelota en los bordes y en las paletas.
- La pelota se acelera con cada golpe.
- Marcador en pantalla y en consola en cada ronda.
- Mensaje del ganador y marcador final.

---

## ¿CÓMO EJECUTARLO?

Se necesita tener Python 3 instalado. No hace falta instalar nada más, porque `turtle` y `time` ya vienen con Python.

```
python ProyectoPingPong-MateoBravo.py
```

---

## LO QUE APLIQUÉ DE LA MATERIA

| Tema | Dónde lo usé |
|---|---|
| Variables | `puntosJugadorUno`, `puntosJugadorDos`, `puntosParaGanar`, `velocidadX`, `velocidadY` |
| `input` y `print` | Para ingresar las teclas y mostrar las rondas y el ganador |
| Condicionales `if / else` | Para los rebotes, los puntos y el ganador |
| Bucles `while` | Para validar las teclas, para el bucle principal y para el movimiento de la pelota |
| Tuplas | `tamanoCancha` y `colores`, porque son datos que no cambian |
| Diccionario | `controles`, guarda la tecla de cada movimiento |
| Funciones | `jugadorUnoArriba()`, `jugadorUnoAbajo()`, `jugadorDosArriba()` y `jugadorDosAbajo()` |
| Herramientas | Visual Studio Code, GitHub y Raptor |

---

## ARCHIVOS DEL REPOSITORIO

- `ProyectoPingPong-MateoBravo.py`: código del juego.
- `Diagramas/`: diagrama de casos de uso, diagrama de flujo y diagrama de arquitectura.
- `DIAGRAMAS - PING PONG ATARI - MATEO BRAVO.rap`: diagrama en Raptor.
- `DIAGRAMAS - PING PONG ATARI - MATEO BRAVO EN FOTO.jpg`: foto del diagrama en Raptor.
- `VIDEO EXPLICANDO`: enlace del video donde explico mi proyecto.

---

## DIAGRAMAS

### CASOS DE USO
![Casos de uso](Diagramas/Casos%20de%20Uso.png)

### DIAGRAMA DE FLUJO
![Diagrama de flujo](Diagramas/Diagrama%20de%20Flujo.png)

### ARQUITECTURA
![Arquitectura](Diagramas/Arquitectura.png)
