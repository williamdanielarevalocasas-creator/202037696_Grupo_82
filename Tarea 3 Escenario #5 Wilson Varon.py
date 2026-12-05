"""Configuración y consulta de registros para controlador MPPT Phocos.

Módulo de búsqueda segura por dirección hexadecimal o fuente de hardware.
"""

MAX_INTENTOS = 20

# Diccionario de datos del MPPT Phocos
mppt_phocos = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True,
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True,
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False,
    },
}


def buscar_registro(criterio):
    """Busca en el diccionario por dirección o hardware_source."""
    criterio_limpio = criterio.strip().upper()
    direccion_clave = criterio.strip().lower()

    # 1. Búsqueda directa por dirección hexadecimal (llaves en minúsculas)
    resultado = mppt_phocos.get(direccion_clave)
    if resultado:
        return direccion_clave, resultado

    # 2. Búsqueda por nombre de hardware_source
    for direccion, especificaciones in mppt_phocos.items():
        if especificaciones.get("hardware_source") == criterio_limpio:
            return direccion, especificaciones

    return None, None


def main():
    """Ejecuta el ciclo interactivo de consulta de registros MPPT."""
    print("=== SISTEMA DE CONSULTA MPPT PHOCOS ===")
    print("Puede buscar por Dirección (ej. 0x10) o Fuente (ej. BATTERY).")
    print("Escriba 'SALIR' para terminar.\n")

    intentos = 0

    while intentos < MAX_INTENTOS:
        intentos += 1
        entrada = input(
            f"[{intentos}/{MAX_INTENTOS}] Ingrese su búsqueda: "
        )

        if entrada.strip().upper() == "SALIR":
            print("Cierre de sesión seguro. Programa terminado.")
            break

        direccion, datos = buscar_registro(entrada)

        if datos:
            print("\n" + "=" * 40)
            print(f" REGISTRO ENCONTRADO: {direccion}")
            print("=" * 40)
            print(
                f" Fuente de Hardware : "
                f"{datos.get('hardware_source', 'N/D')}"
            )
            print(
                f" Valor Máximo Seguro: "
                f"{datos.get('max_safe_value', 'N/D')} V/A"
            )
            print(
                f" Flag del Sistema   : "
                f"{datos.get('system_flag', 'N/D')}"
            )
            print("=" * 40 + "\n")
        else:
            print(
                f"❌ No se encontró ningún registro que coincida "
                f"con '{entrada}'.\n"
            )

    else:
        print(
            "⚠️ Alerta de Seguridad: Se alcanzó el límite máximo de "
            "consultas consecutivas."
        )
        print("Ciclo detenido para prevenir sobrecarga de memoria.")


if __name__ == "__main__":
    main()
