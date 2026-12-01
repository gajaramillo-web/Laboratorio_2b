# Laboratorio 2B - Escaner de puertos Ecotec
#Revisar los puertos abiertos de mi propio equipo solo admite IP 127.0.0.1 o localhost
import socket

print("ESCANEO DE PUERTOS ECOTEC")

respuesta = "s"

#Ciclo pincipal: este se repite mientras la respuesta sea s, si o sí
while respuesta == "s" or respuesta == "si" or respuesta ("sí"):

# 1. La direccion solo se acepta que sea 127.0.0.1 o localhost
    direccion_ip = input("Direccion a escanear (Enter = 127.0.0.1): ").strip()
    if direccion_ip == "":
        direccion_ip = "127.0.0.1"
    if direccion_ip !="127.0.0.1" and direccion_ip != "localhost":
        print("AVISO: solo se puede escanar este equipo (127.0.0.1 o localhost).")
        continue
    break

#2. Solicitar el rango de puertos y validar
while True:
    try:
        puerto_inicial = int(input("Puerto inicial: "))
        puerto_finaL = int(input("Puerto final: "))
    except ValueError:
        print("AVISO: ingrese solo numeros que sean enteros")
        continue
    if puerto_inicial < 1 or puerto_finaL > 65535 or puerto_inicial > puerto_finaL:
        print("AVISO: rango no permitido. Use solo puertos del 1 al 65535 y el puerto inicial no puede ser mayor al final")
        continue
    break

# 3. Escaneo de cada puerto del rango (range no incluye el ultimo, por eso debe  +1)
puerto_abierto =[]
puerto_revisado = 0
print("Escaneado", direccion_ip, "...")

for puerto in range(puerto_inicial, puerto_finaL +1):
    conexion = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    conexion.settimeout(0.5)
    codigo_respuesta = conexion.connect_ex((direccion_ip, puerto))
    conexion.close()
    puerto_revisado +=1

# 4. Mostrar solo puertos que estan abiertos con el servicio (match-case)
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
            servicio = "PUERTO INSEGURO"
        case _:
            servicio = "DATO ERRONEO"
    print(puerto, "-> ABIERTO .", servicio)

# 5. Detalles del escaneo realizado

print("******RESUMEN TOTAL******")
print("Puertos validados:", puerto_revisado)
print("Puertos abiertos:", puerto_abierto)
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

