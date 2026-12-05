# mppt_config.py

# Diccionario de datos del MPPT Phocos
mppt_phocos = {
    "0x10": {
        "hardware_source": "PV_ARRAY", 
        "max_safe_value": 150.0, 
        "system_flag": True
    },
    "0x11": {
        "hardware_source": "BATTERY", 
        "max_safe_value": 60.0, 
        "system_flag": True
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY", 
        "max_safe_value": 20.0, 
        "system_flag": False
    }
}

def buscar_registro(criterio):
    """Busca en el diccionario por dirección hexadecimal o hardware_source usando .get()"""
    criterio_limpio = criterio.strip().upper()
    
    # 1. Intento de búsqueda directa por dirección Hexadecimal usando .get()
    resultado = mppt_phocos.get(criterio.strip().lower()) # Las llaves están en minúsculas '0x10'
    
    if resultado:
        return criterio.strip().lower(), resultado

    # 2. Si no se encuentra, busca por el nombre de hardware_source
    for direccion, especificaciones in mppt_phocos.items():
        if especificaciones.get("hardware_source") == criterio_limpio:
            return direccion, especificaciones
            
    return None, None

def main():
    print("=== SISTEMA DE CONSULTA MPPT PHOCOS ===")
    print("Puede buscar por Dirección (ej. 0x10) o por Fuente (ej. BATTERY).")
    print("Escriba 'SALIR' para terminar.\n")
    
    # Control numérico para evitar desbordamiento por ciclos infinitos
    intentos = 0
    MAX_INTENTOS = 20 
    
    while intentos < MAX_INTENTOS:
        intentos += 1
        
        entrada = input(f"[{intentos}/{MAX_INTENTOS}] Ingrese su búsqueda: ")
        
        if entrada.strip().upper() == "SALIR":
            print("Cierre de sesión seguro. Programa terminado.")
            break
            
        direccion, datos = buscar_registro(entrada)
        
        if datos:
            print("\n" + "="*40)
            print(f" REGISTRO ENCONTRADO: {direccion}")
            print("="*40)
            print(f" Fuente de Hardware : {datos.get('hardware_source', 'N/D')}")
            print(f" Valor Máximo Seguro: {datos.get('max_safe_value', 'N/D')} V/A")
            print(f" Flag del Sistema   : {datos.get('system_flag', 'N/D')}")
            print("="*40 + "\n")
        else:
            print(f"❌ No se encontró ningún registro que coincida con '{entrada}'.\n")
            
    else:
        # Se ejecuta solo si el ciclo while termina por agotar los intentos
        print("⚠️ Alerta de Seguridad: Se alcanzó el límite máximo de consultas consecutivas.")
        print("Ciclo detenido para prevenir sobrecarga de memoria.")

if __name__ == "__main__":
    main()
