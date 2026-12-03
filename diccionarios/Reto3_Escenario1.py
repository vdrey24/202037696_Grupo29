# Tarea 3 - Lenguajes Interpretados (202037696)
# Escenario 1: Sensor BME680 (I2C) - Consulta segura con .get()
 
mapa_bme680 = {
    "0x60": {"status": True,  "calib_val": 12, "limit": 100},
    "0x61": {"status": True,  "calib_val": 55, "limit": 200},
    "0x62": {"status": False, "calib_val": 88, "limit": 90},
}
 
# Indice auxiliar: nombre del registro -> direccion hexadecimal
nombres = {
    "config_filtro": "0x60",
    "control_gas": "0x61",
    "datos_humedad": "0x62",
}
 
MAX_CONSULTAS = 5   # control numerico: tope de iteraciones del ciclo
MAX_LONGITUD = 20   # control numerico: tope de caracteres por entrada
 
 
def normalizar(entrada):
    """Convierte la entrada del usuario en una clave del diccionario."""
    texto = entrada.strip().lower()
    if texto in nombres:
        return nombres[texto]
    if not texto.startswith("0x"):
        texto = "0x" + texto
    return texto
 
 
print("=== Consulta de registros BME680 ===")
print("Registros:", ", ".join(mapa_bme680), "| Nombres:", ", ".join(nombres))
print("Escriba 'salir' para terminar.\n")
 
for consulta in range(1, MAX_CONSULTAS + 1):
    entrada = input(f"[{consulta}/{MAX_CONSULTAS}] Direccion o nombre: ")
    if entrada.strip().lower() == "salir":
        break
    if len(entrada) > MAX_LONGITUD:
        print("  Entrada demasiado larga. Intente de nuevo.\n")
        continue
 
    clave = normalizar(entrada)
    registro = mapa_bme680.get(clave)  # .get() devuelve None, no genera error
 
    if registro is None:
        print(f"  Registro '{entrada.strip()}' no encontrado en el mapa.\n")
    else:
        print(f"  Registro   : {clave}")
        print(f"  status     : {registro.get('status')}")
        print(f"  calib_val  : {registro.get('calib_val')}")
        print(f"  limit      : {registro.get('limit')}\n")
else:
    print("Se alcanzo el maximo de consultas permitido.")
 
print("Fin del programa.")