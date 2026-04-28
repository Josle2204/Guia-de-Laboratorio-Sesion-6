# Sistema de Monitoreo V1

# Variable global
LIMITE_TEMPERATURA = 50

def mostrar_estado(temp):
    if temp > LIMITE_TEMPERATURA:
        print("ALERTA: Temperatura alta")
    else:
        print("Estado normal")

# Programa principal
temperatura = float(input("Ingrese temperatura: "))
mostrar_estado(temperatura)