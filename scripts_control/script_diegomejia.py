temperatura = 100
sistema_activo = True

# limite la simulación a 5 ciclos
ciclo = 0
max_ciclos = 5

while sistema_activo and ciclo < max_ciclos:

    # Verificar la condición crítica
    if temperatura >= 130:
        print("ALERTA CRÍTICA: Parada de emergencia")
        sistema_activo = False

    # Calentar hasta llegar al rango de trabajo
    elif temperatura < 115:
        print("Estado: Calentando autoclave")
        temperatura += 2

    # Fase estable de esterilización
    elif 115 <= temperatura <= 121:
        print("Estado: Fase estable de esterilización")
        temperatura += 1

    # Enfriar si sale del rango estable
    else:
        print("Estado: Enfriamiento activo")
        temperatura -= 3

    print(f"Ciclo: {ciclo + 1}")
    print(f"Temperatura actual: {temperatura} °C")
    print("-" * 30)

    ciclo += 1
# Mensaje final
if ciclo >= max_ciclos:
    print("Fin de la simulación: límite de ciclos alcanzado.")
else:
    print("Sistema detenido por condición crítica.")
