
# 🏓 Ping Pong Atari en Python

**Proyecto Integrador – Lógica de Programación (UIDE)**
*El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas*

- **Integrante:** Diego Mateo Bravo Narváez
- **Carrera:** Ingeniería en Software, primer semestre
- **Fecha:** 13 de diciembre de 2026

---

## ¿Qué problema se aborda?

En 1972, el juego Pong de Atari demostró que una computadora también podía servir para entretener y para reunir a dos personas frente a una misma pantalla. Este proyecto recrea ese juego para mostrar cómo unas pocas reglas de lógica pueden convertirse en una experiencia social, y cómo esa tecnología tan simple dio inicio a toda la industria de los videojuegos que conocemos hoy.

## Objetivo del sistema

Programar en Python un juego de Ping Pong para dos jugadores, aplicando lo aprendido en las cuatro unidades de la materia: diagramas, entorno de desarrollo (VS Code y GitHub), estructuras lógicas y repetitivas, estructuras de datos y funciones.

## ¿Cómo se juega?

1. Ejecuta el programa: `python ProyectoPingPong-MateoBravo.py`
2. En la consola, cada jugador confirma sus teclas:
   - **Jugador Uno:** W (arriba) y S (abajo)
   - **Jugador Dos:** I (arriba) y K (abajo)
3. Se abre la ventana del juego. Mueve tu paleta para devolver la pelota.
4. Si la pelota pasa tu paleta, el punto es para el rival.
5. **Gana el primero en llegar a 10 puntos.**

> Solo necesitas Python 3. No hace falta instalar nada más.

## Funcionalidades

- Validación de las teclas de cada jugador en la consola ("VUELVA A INTENTAR" si se equivoca).
- Ventana de juego con dos paletas de colores y una pelota.
- La pelota rebota en los bordes y en las paletas.
- Cada vez que la pelota toca una paleta, se acelera.
- Marcador que se actualiza en cada punto.
- Mensaje con el ganador y resumen en la consola de quién ganó cada punto.

## Lo que aprendí y dónde lo usé

| Tema de la materia | Dónde está en el código |
|---|---|
| Variables | `puntosJugadorUno`, `puntosJugadorDos`, `puntosParaGanar`, `velocidadX`, `velocidadY` |
| Entrada y salida (`input`, `print`) | Validación de teclas y mensajes de cada ronda |
| Condicionales `if / else` | Rebotes, puntos y ganador |
| Bucles `while` | Validación de teclas, bucle principal del juego y movimiento de la pelota |
| Funciones | `jugadorUnoArriba()`, `jugadorUnoAbajo()`, `jugadorDosArriba()` y `jugadorDosAbajo()` mueven las paletas |
| Librerías | `turtle` (ventana del juego) y `time` (velocidad) |

## Archivos del repositorio

- `ProyectoPingPong-MateoBravo.py`: código del juego
- `Diagramas/`: casos de uso, diagrama de flujo y arquitectura (PNG)
- `DIAGRAMAS - PING PONG ATARI - MATEO BRAVO.rap` y su foto `.jpg`: diagrama en Raptor de la validación de jugadores
- `VIDEO EXPLICANDO`: enlace al video demostrativo

## Diagramas

**Casos de uso**
![Casos de uso](Diagramas/Casos%20de%20Uso.png)

**Diagrama de flujo**
![Diagrama de flujo](Diagramas/Diagrama%20de%20Flujo.png)

**Arquitectura**
![Arquitectura](Diagramas/Arquitectura.png)
