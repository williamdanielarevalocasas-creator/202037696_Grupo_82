# ESCENARIO 4: Analizador de Redes Eléctricas Trifásicas
# (Sensor de Potencia Eastron SDM630) - Juan Sebastián Tenza C

power_sdm = {
    "0x00": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250,
    },
    "0x06": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100,
    },
    "0x46": {
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52.0,
    },
}

if __name__ == "__main__":
    print("=== Analizador de Redes Eastron SDM630 - Juan Sebastián Tenza C ===")
    for registro, info in power_sdm.items():
        print(
            f"Registro {registro} | Fase: {info['phase']} | "
            f"Formato: {info['data_format']} | Umbral de alarma: {info['alarm_threshold']}"
        )
