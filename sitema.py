# Sistema de Monitoreo V5 // RETO ADICIONAL

def ingresar_temperatura():
    return float(input("Ingrese temperatura: "))

def validar_temperatura(temp):
    if temp < 0:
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
num_temp_normal = 0
num_temp_alerta = 0

for n in range(3):
    print(f"\n--- Temperatura {n+1} ---")
    temperatura = ingresar_temperatura()

    while temperatura < 0:
        print("\nERROR: Temperatura inválida")
        print("Ingrese nuevamente...")
        print("")
        temperatura = ingresar_temperatura()


    estado = evaluar_temperatura(temperatura, LIMITE_TEMPERATURA)
    mostrar_resultado(estado)

    if estado == "NORMAL":
            num_temp_normal += 1
        
    elif estado == "ALERTA": 
            num_temp_alerta += 1


# Resultados finales
print("\n--- Resumen ---")
print(f"Temperaturas normales: {num_temp_normal}")
print(f"Temperaturas en alerta: {num_temp_alerta}")