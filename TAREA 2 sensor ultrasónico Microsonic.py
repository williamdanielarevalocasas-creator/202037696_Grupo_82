import time

# Inicialización de variables (ajusta los valores según tu prueba)
MAX_CICLOS = 10
nivel = 50  
ciclo = 0

while ciclo < MAX_CICLOS:
    ciclo += 1
    print(f": [Ciclo {ciclo}/{MAX_CICLOS}] Nivel actual: {nivel}%")
    
    if nivel <= 0 or nivel >= 100:
        print("ERROR: Falla de lectura del sensor")
        monitoreo = False
    elif nivel < 15:
        print("Control: Bomba encendida - Nivel bajo")
        nivel += 5
    elif 15 <= nivel <= 85:
        print("Control: Operación hidráulica normal")
        nivel += 2
    else:
        print("Control: Bomba apagada - Tanque lleno")
        nivel -= 4
        
    time.sleep(1)  # Pausa de 1 segundo para leer los mensajes con claridad
    
print("Monitoreo finalizado.")
