import time

# ESCENARIO 1
sistema_activo = True
temperatura = 110
ciclos = 0
max_ciclos = 15

while sistema_activo:
    ciclos += 1

    if temperatura > 130:
        print(f"Temperatura actual: {temperatura} °C")
        print("ALERTA CRITICA: parada de emergencia")
        sistema_activo = False

    elif temperatura > 121:
        print(f"Temperatura actual: {temperatura} °C | Estado: enfriamiento activo (válvula activa).")
        temperatura -= 3

    elif 115 <= temperatura <= 121:
        print(f"Temperatura actual: {temperatura} °C | Estado: fase estable de esterilización")
        temperatura += 1

    else:
        print(f"Temperatura actual: {temperatura} °C | Estado: calentando autoclave (resistencia encendida)")
        temperatura += 2

    if ciclos >= max_ciclos:
        print(f"\nSe alcanzó el límite de {max_ciclos} ciclos de simulación.")
        sistema_activo = False

    time.sleep(1)

print("\nSistema apagado")
