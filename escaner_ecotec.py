# Laboratorio 2B - Escaner de puertos Ecotec
#Revisar los puertos abiertos de mi propio equipo solo admite IP 127.0.0.1 o localhost
import socket

print("ESCANEO DE PUERTOS ECOTEC")

respuesta = "s"

# Ciclo principal: se repite mientras el usuario responda s, si o sí
while respuesta == "s" or respuesta == "si" or respuesta == "sí":

    # 1. Pedir la dirección: solo se acepta 127.0.0.1 o localhost
    while True:
        direccion_ip = input("Direccion a escanear (Enter = 127.0.0.1): ").strip()
        if direccion_ip == "":
            direccion_ip = "127.0.0.1"
        if direccion_ip != "127.0.0.1" and direccion_ip != "localhost":
            print("AVISO: solo puede escanear su propio equipo (127.0.0.1 o localhost).")
            continue
        break

    # 2. Pedir el rango de puertos y validarlo
    while True:
        try:
            puerto_inicial = int(input("Puerto inicial: "))
            puerto_final = int(input("Puerto final: "))
        except ValueError:
            print("AVISO: ingrese solo números enteros.")
            continue
        if puerto_inicial < 1 or puerto_final > 65535 or puerto_inicial > puerto_final:
            print("AVISO: rango no válido. Use puertos de 1 a 65535 y el inicial no puede ser mayor que el final.")
            continue
        break

    # 3. Escanear cada puerto del rango (range no incluye el último, por eso + 1)
    puerto_abierto = []
    puerto_revisado = 0
    print("Escaneado", direccion_ip, "...")

    for puerto in range(puerto_inicial, puerto_final + 1):
        conexion = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        conexion.settimeout(0.5)
        codigo_respuesta = conexion.connect_ex((direccion_ip, puerto))
        conexion.close()
        puerto_revisado += 1

        # 4. Mostrar solo los puertos abiertos con su servicio (match-case)
        if codigo_respuesta == 0:
            puerto_abierto.append(puerto)
            match puerto:
                case 22:
                    servicio = "SSH"
                case 80 | 8080:
                    servicio = "HTTP"
                case 443:
                    servicio = "HTTPS"
                case 3389:
                    servicio = "RDP"
                case 21 | 23:
                    servicio = "INSEGURO"
                case _:
                    servicio = "desconocido"
            print(puerto, "-> ABIERTO .", servicio)

    # 5. Detalles del escaneo realizado
    print("******RESUMEN TOTAL******")
    print("Puertos validados:", puerto_revisado)
    print("Puertos abiertos:", len(puerto_abierto))
    print("Lista de puertos abiertos:", puerto_abierto)

    # 6. Alerta de puertos inseguros con for | else
    for puerto in puerto_abierto:
        if puerto == 21 or puerto == 23:
            print("ALERTA: el puerto abierto es inseguro", puerto)
            break
    else:
        print("No tiene puertos inseguros que esten abiertos")

    # 7. Desea escanear nuevamente
    respuesta = input("¿Desea escanear nuevamente? (s/n): ").strip().lower()

# 8. Mensaje de despedida al usuario
print("Gracias por utilizar el escaneador de puertos Ecotec. ¡Hasta la proxima!")
input("presione enter para cerrar")

