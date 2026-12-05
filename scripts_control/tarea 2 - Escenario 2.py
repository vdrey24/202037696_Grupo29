# ESCENARIO 2 - Dosificación de presión en red de gas
# Transductor XMLP010BC71F - Diego A. Parra Candela

# Umbrales tomados del datasheet del fabricante (Bar)
PRESION_MINIMA = 2.0      # inyectar_gas bajo este valor
PRESION_MAXIMA = 4.5      # abrir_escape sobre este valor
PRESION_RUPTURA = 6.0      # umbral crítico: aborta el lazo
TOTAL_LECTURAS = 10       # tope de lecturas del bus


def monitorear(presion, etiqueta, descripcion):
    """Ejecuta el lazo de control completo para una presión inicial dada."""
    print(
        f"===== Corrida {etiqueta} · {presion:.1f} Bar - {descripcion} =====")

    for lectura in range(TOTAL_LECTURAS):
        print(f"Lectura {lectura+1} | Presión: {presion:.1f} Bar")

        # Enclavamiento de seguridad: prioridad absoluta
        if presion >= PRESION_RUPTURA:
            print("CRÍTICO: Ruptura inminente. Abortar.")
            break

        # Cadena excluyente según rangos del datasheet
        if presion < PRESION_MINIMA:
            print("Acción: Inyectando presión a la red")
            presion += 0.5
        elif PRESION_MINIMA <= presion <= PRESION_MAXIMA:
            print("Acción: Flujo nominal estabilizado")
            presion += 0.1
        else:
            print("Acción: Purga de emergencia abierta")
            presion -= 0.8

    print(f"Fin del monitoreo. Presión final: {presion:.1f} Bar")
    print()


# Las tres corridas exigidas, una tras otra en la misma ejecución
monitorear(1.8, "A", "inyección y flujo nominal")
monitorear(6.2, "B", "aborto por umbral crítico")
monitorear(5.0, "C", "purga de seguridad")
