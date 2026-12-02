# Escenario 4 - ejercicio Control de Flujo en Destiladora de Bioetanol (Flujómetro Electromagnético)
# Juan sebastian Tenza Campos
# Definicion de variables
caudal = 15.0  # Caudal inicial en L/min
turbulencia_sostenida = 0
lote_descartado = False

# Límite de seguridad: máximo 50 iteraciones de control por lote
for ciclo in range(50):
    
    # 1. Control de Turbulencia Sostenida (> 25 L/min)
    if caudal > 25:
        turbulencia_sostenida += 1
        print(f"Alerta: Turbulencia detectada ({turbulencia_sostenida}/3)") # Opcional: para rastrear los intentos
        if turbulencia_sostenida >= 3:  # Umbral de persistencia para "sostenida"
            print("VALIDACIÓN: Lote descartado por turbulencia destructiva")
            lote_descartado = True
            break
            
    # 2. Lógica de Ajuste de Caudal según Datasheet (Solo si NO hay turbulencia)
    elif caudal < 12:
        turbulencia_sostenida = 0  # Se reinicia el contador si el peligro disminuye
        print("Ajuste: Abriendo electroválvula de entrada")
        caudal += 1.5
        
    elif caudal > 18:
        turbulencia_sostenida = 0  # Se reinicia el contador si el peligro disminuye
        print("Ajuste: Cerrando parcialmente la compuerta")
        caudal -= 2.0
        
    else:
        # Caudal óptimo: entre 12 y 18 L/min. No se altera el flujo.
        turbulencia_sostenida = 0  # Se reinicia el contador si el peligro disminuye
        print("Ajuste: Caudal de destilación en zona óptima")
