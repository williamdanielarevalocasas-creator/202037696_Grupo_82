# ======================================================
# TAREA 4
# Escenario 2 - Filtrado de Ruido Térmico
# Edwin Mauricio Celis Ramos
# ======================================================

temperaturas_caldera = [110.5, 112.3, 115.8, 111.2, 118.4] * 2000


def filtrar_ruido_termico_optimizado():
    temperaturas_filtradas = []
    suma_acumulada = 0

    for i, temperatura in enumerate(temperaturas_caldera):
        suma_acumulada += temperatura
        promedio = suma_acumulada / (i + 1)
        temperaturas_filtradas.append(promedio)

    return temperaturas_filtradas


resultado_opt = filtrar_ruido_termico_optimizado()

print("Primeros 10 resultados:")
print(resultado_opt[:10])