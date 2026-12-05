# ESCENARIO 4: Control de Flujo en Destiladora de Bioetanol
caudal = 10.0  # valor inicial de referencia, litros por minuto

for ciclo in range(50):
    if caudal > 25:
        print(
            f"VALIDACIÓN: Lote descartado por turbulencia "
            f"en el ciclo {ciclo + 1}"
        )
        break
    elif caudal < 12:
        print("Ajuste: Abriendo electroválvula de entrada")
        caudal += 1.5
    elif caudal >= 12 and caudal <= 18:
        print("Ajuste: Caudal de destilación en zona óptima")
        caudal += 0.1
    else:
        print("Ajuste: Cerrando compuerta por exceso de flujo")
        caudal -= 2.0
else:
    print(
        f"Simulación completada: se alcanzaron las {ciclo + 1} "
        "iteraciones sin turbulencia"
    )

print(f"Caudal final: {caudal:.2f} L/min")
