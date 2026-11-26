#Tarea 2
# ==============================================================================
# PASO 4: Script de Consulta Segura para Registros del BME680 (I2C)
# William Daniel Arevalo Casas
# ==============================================================================

# Diccionario anidado corregido del Escenario 1
mapa_bme680 = {
    "0x60": {
        "descripcion": "Configuración de Filtro",
        "status": True,
        "calib_val": 12,
        "limit": 100
    },
    "0x61": {
        "descripcion": "Control de Gas",
        "status": True,
        "calib_val": 55,
        "limit": 200
    },
    "0x62": {
        "descripcion": "Datos de Humedad",
        "status": False,
        "calib_val": 88,
        "limit": 90
    }
}

MAX_INTENTOS = 5  # Control numérico para evitar ejecuciones o iteraciones infinitas
intentos = 0

print("=== SISTEMA DE CONSULTA DE REGISTROS BME680 ===")
print("Direcciones disponibles: 0x60, 0x61, 0x62\n")

while intentos < MAX_INTENTOS:
    print(f"--- Consulta {intentos + 1} de {MAX_INTENTOS} ---")
    direccion = input("Ingrese la dirección hexadecimal a consultar (o 'salir' para finalizar): ").strip()

    if direccion.lower() == "salir":
        print("Finalizando sesión de consulta.")
        break

    # Consulta segura utilizando el método .get()
    registro = mapa_bme680.get(direccion)

    if registro:
        print(f"\n[+] Registro encontrado ({direccion}):")
        print(f"    - Descripción : {registro.get('descripcion', 'N/A')}")
        print(f"    - Estado      : {'Activo' if registro.get('status') else 'Inactivo'}")
        print(f"    - Calibración : {registro.get('calib_val')}")
        print(f"    - Límite Op.  : {registro.get('limit')}\n")
    else:
        print(f"\n[-] Error: La dirección '{direccion}' no existe en el mapa de registros.\n")

    intentos += 1

if intentos >= MAX_INTENTOS:
    print("Se ha alcanzado el límite máximo de consultas permitidas.")