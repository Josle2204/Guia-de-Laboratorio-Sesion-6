# Sistema de Monitoreo V4 (Me olvide modificar antes)

def ingresar_temperatura():
    return float(input("Ingrese temperatura: "))

def validar_temperatura(temp):
    if temp < 0:
        print("ERROR: Temperatura inválida")
        return False
    
    return True

def evaluar_temperatura(temp, limite):
    if temp > limite:
        return "ALERTA"
    return "NORMAL"

def mostrar_resultado(estado):
    print(f"Estado: {estado}")


# Programa principal
LIMITE_TEMPERATURA = 50

temperatura = ingresar_temperatura()

if validar_temperatura(temperatura):
    estado = evaluar_temperatura(temperatura, LIMITE_TEMPERATURA)
    mostrar_resultado(estado)