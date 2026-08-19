import random

from clases.enemigo import Enemigo
from clases.jugador import Jugador


def main():
    nombre_jugador = input(
        "Bienvenido a la aventura en el Espacio! Por favor ingrese su nombre: "
    )
    jugador = Jugador(nombre_jugador)

    enemigos = [
        Enemigo("Alien", 50, 10),
        Enemigo("Robot", 30, 5),    
        Enemigo("Monstruo", 70, 15),
    ]

    enemigos_derrotados = []

    print("Comienza la aventura!")

    while enemigos:
        enemigo_actual = random.choice(enemigos)
        if enemigo_actual in enemigos_derrotados:
            continue

        print(f"Ha aparecido un enemigo: {enemigo_actual}")

        while enemigo_actual.salud > 0:
            accion = input("¿Qué deseas hacer? (atacar/huir): ").lower()

            if accion == "atacar":
                dano_jugador = jugador.atacar()
                print(
                    f"Has atacado al {enemigo_actual.nombre} y le has hecho {dano_jugador} de daño."
                )
                enemigo_actual.recibir_dano(dano_jugador)
                if enemigo_actual.salud <= 0:
                    dano_enemigo = enemigo_actual.atacar()
                    print(
                        f"El {enemigo_actual.nombre} te ha hecho {dano_enemigo} de daño."
                    )
                    jugador.recibir_dano(dano_enemigo)

            elif accion == "huir":
                print("Has decidido huir. La aventura termina aquí.")
                break

        if jugador.salud <= 0:
            print("Has sido derrotado. Fin del juego.")
            break

        if enemigo_actual.salud <=0:
            enemigos_derrotados.append(enemigo_actual)
            enemigos.remove(enemigo_actual)

        jugador.ganar_experiencia(20)

        continuar = input("¿Deseas continuar la aventura? (si/no): ").lower()

        if continuar != "si":
            print("Gracias por jugar. ¡Hasta la próxima!")
            break

    if not enemigos:
        print('Felicidades has derrotado a todos los enemigos')


if __name__ == '__main__':
    main()
