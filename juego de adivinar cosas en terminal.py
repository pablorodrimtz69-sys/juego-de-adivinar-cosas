# Secretos y pistas al azar
import random
# limpiadora para evitar respuestas falsas
def limpiar(texto):
    texto = texto.strip()
    palabras = texto.split(" ")
    if palabras[0] == "el" or palabras[0] == "la" or palabras[0] == "los" or palabras[0] == "las":
        palabras = palabras[1:]
    texto = "" "".join(palabras)
    return texto
secreto = [
    {"pista": "Es un animal que ladra", "respuesta": "perro"},
    {"pista": "Es un animal que maulla", "respuesta": "gato"},
    {"pista": "Es un animal que tiene trompa", "respuesta": "elefante"},
    {"pista": "Es un animal que tiene rayas", "respuesta": "cebra"},
    {"pista": "Es un animal que tiene cuernos", "respuesta": "vaca"},
    {"pista": "Es un animal que tiene patas largas", "respuesta": "jirafa"},
    {"pista": "Es un animal que tiene alas", "respuesta": "pajaro"},
    {"pista": "Es un animal que tiene caparazon", "respuesta": "tortuga"},
    {"pista": "Es un animal que tiene colmillos", "respuesta": "tigre"},
    {"pista": "Es un animal que tiene melena", "respuesta": "leon"},
    {"pista": "Adivina el animal que es conocido por su habilidad para cambiar de color y camuflarse en su entorno", "respuesta": "camaleon"},
    {"pista": "Adivina el animal que es conocido por su habilidad para volar y su canto melodioso", "respuesta": "pajaro"},
    {"pista": "Adivina el animal que es conocido por su habilidad para nadar y su caparazon duro", "respuesta": "tortuga"},
    {"pista": "Adivina el animal que es conocido por su habilidad para correr y su velocidad", "respuesta": "guepardo"},
    {"pista": "Adivina el animal que es conocido por su habilidad para trepar arboles y su cola prensil", "respuesta": "mono"},
    {"pista": "Adivina el animal que es conocido por su habilidad para cazar en manada y su fuerza", "respuesta": "lobo"},
    {"pista": "Adivina el animal que es conocido por su habilidad para saltar y su lengua larga", "respuesta": "rana"},
    {"pista": "Adivina el animal que es conocido por su habilidad para excavar y su cuerpo alargado", "respuesta": "topo"},
    {"pista": "Adivina el animal que es conocido por su habilidad para trepar arboles y su pelaje suave", "respuesta": "ardilla"},
    {"pista": "Adivina el animal que es conocido por su habilidad para cazar y su camuflaje", "respuesta": "leopardo"},
    {"pista": "Adivina el animal que es conocido por su habilidad para nadar y su cuerpo alargado", "respuesta": "serpiente"},
    {"pista": "Adivina el animal que es conocido por su habilidad para volar y su pico largo", "respuesta": "colibri"},
    {"pista": "Adivina el celular que es conocido por su habilidad para hacer llamadas y enviar mensajes", "respuesta": "telefono"},
    {"pista": "Adivina el celular que es conocido por su habilidad para navegar por internet y descargar aplicaciones", "respuesta": "smartphone"},
    {"pista": "Adivina el celular que es conocido por su habilidad para tomar fotos y grabar videos", "respuesta": "camara"},
    {"pista": "Adivina el celular que es conocido por su habilidad para reproducir musica y videos", "respuesta": "reproductor"},
    {"pista": "Adivina el celular que es conocido por su habilidad para jugar videojuegos y aplicaciones", "respuesta": "consola"},
    {"pista": "Adivina el celular que es conocido por su habilidad para enviar correos electronicos y mensajes de texto", "respuesta": "email"},
    {"pista": "Adivina el celular que es conocido por su habilidad para hacer videollamadas y conferencias", "respuesta": "videollamada"},
    {"pista": "Adivina el celular que es conocido por su habilidad para almacenar archivos y documentos", "respuesta": "almacenamiento"},
    {"pista": "Adivina el celular que es conocido por su habilidad para conectarse a redes sociales y compartir contenido", "respuesta": "redes sociales"},
    {"pista": "Adivina el celular que es conocido por su habilidad para realizar pagos y transacciones en linea", "respuesta": "billetera electronica"},
    {"pista": "Adivina el hardware que es conocido por su habilidad para procesar datos y ejecutar programas", "respuesta": "computadora"},
    {"pista": "Adivina el hardware que es conocido por su habilidad para almacenar datos y archivos", "respuesta": "disco duro"},
    {"pista": "Adivina el hardware que es conocido por su habilidad para mostrar informacion y contenido visual", "respuesta": "monitor"},
    {"pista": "Adivina el hardware que es conocido por su habilidad para recibir y enviar datos a traves de la red", "respuesta": "tarjeta de red"},
    {"pista": "Adivina el hardware que es conocido por su habilidad para generar sonido y musica", "respuesta": "tarjeta de sonido"},
    {"pista": "Adivina el hardware que es conocido por su habilidad para capturar imagenes y videos", "respuesta": "camara web"},
    {"pista": "Adivina el hardware que es conocido por su habilidad para imprimir documentos y fotos", "respuesta": "impresora"},
    {"pista": "Adivina el hardware que es conocido por su habilidad para leer y escribir datos en discos opticos", "respuesta": "lector de CD/DVD"},
    {"pista": "Adivina el hardware que es conocido por su habilidad para enfriar y mantener la temperatura adecuada del sistema", "respuesta": "ventilador"},
    {"pista": "Adivina el sistema operativo que es conocido por su habilidad para ejecutar aplicaciones y programas", "respuesta": "windows"},
    {"pista": "Adivina el sistema operativo que es conocido por su habilidad para ejecutar aplicaciones y programas de codigo abierto", "respuesta": "linux"},
    {"pista": "Adivina el sistema operativo que es conocido por su habilidad para ejecutar aplicaciones y programas de Apple", "respuesta": "macOS"},
    {"pista": "Adivina el sistema operativo que es conocido por su habilidad para ejecutar aplicaciones y programas de Google", "respuesta": "android"},
    {"pista": "Adivina el sistema operativo que es conocido por su habilidad para ejecutar aplicaciones y programas de Apple en dispositivos moviles", "respuesta": "iOS"},
    {"pista": "Adivina el sistema solar que es conocido por su habilidad para mantener la vida en la Tierra", "respuesta": "sol"},
    {"pista": "Adivina el planeta que es conocido por ser el hogar de la vida", "respuesta": "tierra"},
    {"pista": "Adivina el planeta conocido por su color rojo", "respuesta": "marte"},
    {"pista": "Adivina el planeta mas cercano al Sol", "respuesta": "mercurio"},
    {"pista": "Adivina el planeta conocido por sus anillos", "respuesta": "saturno"},
    {"pista": "Adivina el planeta mas grande del sistema solar", "respuesta": "jupiter"},
    {"pista": "Adivina la planta que es conocida por producir oxigeno y tener flores amarillas", "respuesta": "girasol"},
    {"pista": "Adivina la planta que es conocida por sus flores rojas y espinas", "respuesta": "rosa"},
    {"pista": "Adivina la planta que es conocida por sus flores blancas y su aroma dulce", "respuesta": "lirio"},
    {"pista": "Adivina la planta que es conocida por su aroma intenso y flores moradas", "respuesta": "lavanda"},
    {"pista": "Adivina la planta que es conocida por sus flores grandes y azules", "respuesta": "hortensia"},
    {"pista": "Adivina la planta que es conocida por sus flores rosas", "respuesta": "peonia"},
    {"pista": "Adivina la planta que es conocida por sus flores naranjas", "respuesta": "calendula"},
    {"pista": "Adivina la planta que es conocida por sus flores violetas", "respuesta": "violeta"},
    {"pista": "Adivina la planta que es conocida por sus flores blancas y su aroma dulce", "respuesta": "gardenia"}
]
#guardar puntos y cargar puntos
def guardar_puntos(puntos):
    archivo = open("puntos.txt", "w")
    archivo.write(str(puntos))
def cargar_puntos():
    try:
        archivo = open("puntos.txt", "r")
        puntos = int(archivo.read())
        archivo.close()
        return puntos
    except:
        return 0
puntos = cargar_puntos()

while True:
    # Menú principal
    print("\n" + "="*30)
    print("¡Bienvenido al juego de adivinar cosas!")
    print("="*30)
    print("1. Jugar")
    print("2. Salir")
    print("3. instrucciones")
    print("4. creditos")
    print("5. idiomas")
    print("="*30)
    opcion = input("Elige una opción: ").lower().strip()
    if opcion == "1" or opcion == "jugar":
        print("\n¡Comencemos a jugar!")
        input("Presiona Enter para continuar...")
        # las reglas salen despues de pulsar enter, para que el jugador pueda leerlas antes de empezar a jugar
        print("\n Reglas del juego:")
        print("1. Se te dará una pista y tendrás que adivinar la respuesta.")
        print("2. Si adivinas correctamente, ganarás puntos.")
        print("3. Si no adivinas, perderás puntos.")
        print("4. si quieres salir del juego, puedes hacerlo en cualquier momento escribiendo 'salir'.")
        print("5. mientras mas avanzes, mas dificil se pondra el juego.")
        print("6. tus puntos no se reinician al salir del juego, puedes seguir jugando cuando quieras.")
        print("7. si quieres reiniciar tus puntos, puedes hacerlo en cualquier momento escribiendo 'reiniciar'.")
        print("8. si quieres ver tus puntos, puedes hacerlo en cualquier momento escribiendo 'puntos'.")
        print("9. si quieres ver las instrucciones, puedes hacerlo en cualquier momento escribiendo 'instrucciones'.")
        print("10. tus puntos se guardaran al salir del juego.")
        input("\n presiona enter para jugar...")
        while True:
            elegido = random.choice(secreto)
            secreto_elegido = elegido["respuesta"]
            pista = elegido["pista"]
            respuesta = input("\npista: " + pista + "\nque es? ").lower().strip()
            respuesta_limpia = limpiar(respuesta)
            if respuesta == "salir":
                guardar_puntos(puntos)
                print("\ntus puntos se han guardadon:" + str(puntos))
                input("presiona enter para volver al menú principal...")
                break
            elif respuesta == "puntos":
                print("\ntus puntos son:" + str(puntos))
            elif respuesta_limpia == secreto_elegido:
                puntos = puntos + 10
                guardar_puntos(puntos)
                print("\n¡Correcto! Has ganado 10 puntos. Tus puntos actuales son: " + str(puntos))
            else:
                puntos = puntos - 5
                guardar_puntos(puntos)
                print("\n¡Incorrecto! Has perdido 5 puntos. Tus puntos actuales son: " + str(puntos))
                
    elif opcion == "3" or opcion == "instrucciones":
        # instrucciones del juego
        print("\n instrucciones:")
        print("1. El juego consiste en adivinar cosas.")
        print("2. Se te dará una pista y tendrás que adivinar la respuesta.")
        print("3. Si adivinas correctamente, ganarás puntos.")
        print("4. Si no adivinas, perderás puntos.")
        print("5. Puedes jugar tantas veces como quieras.")
        print("6. este juego no tiene fin, puedes jugar hasta que quieras.")
        print("7. mientras mas avanzes, mas dificil se pondra el juego.")
        input("\n presiona Enter para volver al menú principal...")
    elif opcion == "4" or opcion == "creditos":
        # creditos del juego
        print("\n Créditos:")
        print("Este juego fue creado por [Tu Nombre].")
        print("Gracias por jugar y disfrutar del juego.")
        print("Si tienes alguna sugerencia o comentario, no dudes en contactarme.")
        print("deja tu comentario en la pagina de github del juego.")
        print("si quieres colaborar con el juego, puedes hacerlo en la pagina de github del juego.")
        print("si hay errores en el juego, puedes reportarlos en la pagina de github del juego.")
        print("si quieres saber como se hizo el juego, puedes verlo en la pagina de github del juego.")
        print("hecho en mexico")
        print("hecho en Python")
        print("version 1.0")
        input("\n presiona Enter para volver al menú principal...")
    elif opcion == "5" or opcion == "idiomas":
        # idiomas del juego
        print("\n Idiomas:")
        print("Actualmente, el juego está disponible en español.")
        print("Si deseas colaborar con la traducción a otros idiomas, puedes hacerlo en la página de GitHub del juego.")
        print("cada version nueva del juego, se agregaran mas idiomas.")
        input("\n presiona Enter para volver al menú principal...")
    elif opcion == "2" or opcion == "salir":
        print("\n¡Gracias por jugar! ¡Hasta luego!")
        break