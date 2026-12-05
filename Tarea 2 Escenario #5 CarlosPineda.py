"""Tarea 2 - Escenario 5: Chequeo y monitoreo de banco de baterías.

Módulo de supervisión de voltaje y protecciones térmicas o de carga.
"""

MAX_CICLOS = 20

voltios = 24.0
chequeo_baterias = True
ciclo = 0

while chequeo_baterias and ciclo < MAX_CICLOS:
    print(f"\nCiclo de muestreo: {ciclo + 1}")
    print(f"Voltaje : {voltios:.1f} V")

    if voltios > 30:
        print("PELIGRO: Sobretensión extrema. Fusible abierto.")
        chequeo_baterias = False
    elif voltios < 21:
        print("Protección: Desconexión de carga por descarga")
        voltios += 1.0
    elif 21 <= voltios <= 27.5:
        print("Protección: Sistema operativo en flotación")
        voltios += 0.2
    else:
        print("Protección: Disipador térmico activado")
        voltios -= 1.5

    ciclo += 1

print("\nFin del monitoreo del banco de baterías.")
