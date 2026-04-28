# Sistema de Monitoreo V1

# Variable global
LIMITE_TEMPERATURA = 50

def ingresar_temperatura():
    return float(input("Ingrese temperatura: "))

def validar_temperatura(temp):
    if temp < 0:
        print("ERROR: Temperatura inválida")
        return False
    
    return True

def evaluar_temperatura(temp):
    if temp > LIMITE_TEMPERATURA:
        return "ALERTA"
    return "NORMAL"

def mostrar_resultado(estado):
    print(f"Estado: {estado}")


# Programa principal
temperatura = ingresar_temperatura()

if validar_temperatura(temperatura):
    estado = evaluar_temperatura(temperatura)
    mostrar_resultado(estado)