# Sistema de Monitoreo V1

# Variable global
LIMITE_TEMPERATURA = 50

def validar_temperatura(temp):
    if temp < 0:
        print("ERROR: Temperatura inválida")
        return False
    
    return True

def mostrar_estado(temp):
    if temp > LIMITE_TEMPERATURA:
        print("ALERTA: Temperatura alta")
    else:
        print("Estado normal")


# Programa principal
temperatura = float(input("Ingrese temperatura: "))

if validar_temperatura(temperatura):
    mostrar_estado(temperatura)