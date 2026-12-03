# ======================================================
# TAREA 3
# Escenario 2 - MPU6050
# Edwin Mauricio Celis Ramos
# ======================================================

imu_map = {
    "WHO_AM_I": {
        "addr": 0x75,
        "type": "uint8",
        "unit": "ID"
    },

    "ACCEL_XOUT_H": {
        "addr": 0x3B,
        "type": "int16",
        "unit": "g"
    },

    "GYRO_ZOUT_H": {
        "addr": 0x47,
        "type": "int16",
        "unit": "°/s"
    }
}

registro = input("Ingrese el nombre del registro: ")

resultado = imu_map.get(registro)

if resultado:
    print("Información del registro:")
    print("Dirección:", hex(resultado["addr"]))
    print("Tipo:", resultado["type"])
    print("Unidad:", resultado["unit"])
else:
    print("Error: Registro no encontrado.")