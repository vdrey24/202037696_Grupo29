# ==================================================
# Escenario 3: Medidor de flujo ultrasonico TUF-2000M
# Consulta de registros con acceso seguro .get()
# ==================================================

modbus_tuf = {
    "0x01": {"unit": "m3/h", "multiplier": 0.1,
             "modbus_type": "Holding"},
    "0x03": {"unit": "m/s", "multiplier": 0.01,
             "modbus_type": "Input"},
    "0x09": {"unit": "m3", "multiplier": 1.0,
             "modbus_type": "Holding"}
}

# Tabla auxiliar: consulta por nombre sin alterar
# la jerarquia del mapa de memoria principal.
NOMBRES_REGISTROS = {"caudal instantaneo": "0x01",
                     "velocidad del fluido": "0x03",
                     "totalizador positivo": "0x09"}

# Control numerico del ciclo: evita desbordamientos
MAX_CONSULTAS = 3


def normalizar_entrada(texto):
    """Devuelve la clave hexadecimal a partir del
    nombre o de la direccion digitada."""
    dato = texto.strip().lower()
    if dato in NOMBRES_REGISTROS:
        return NOMBRES_REGISTROS[dato]
    if dato.startswith("0x"):
        dato = dato[2:]
    if dato != "" and all(c in "0123456789abcdef"
                          for c in dato):
        return "0x" + dato.zfill(2)
    return dato


def mostrar_registro(direccion, espec):
    """Imprime especificaciones con .get()."""
    print("\n--- REGISTRO " + direccion + " ---")
    print("Unidad de medida : " +
          str(espec.get("unit", "No definido")))
    print("Factor de escala : " +
          str(espec.get("multiplier", "No definido")))
    print("Tipo Modbus      : " +
          str(espec.get("modbus_type", "No def.")))
    print("-" * 42)


print("=" * 54)
print(" CONSULTA DE REGISTROS MODBUS - TUF-2000M")
print("=" * 54)
print("Registros disponibles: 0x01, 0x03, 0x09")
print("Tambien por nombre: Caudal Instantaneo,")
print("Velocidad del Fluido o Totalizador Positivo.")
print("Limite de consultas: " + str(MAX_CONSULTAS))

consultas = 0
exitosas = 0

while consultas < MAX_CONSULTAS:   # ciclo acotado
    restantes = MAX_CONSULTAS - consultas
    entrada = input("\n[" + str(restantes) +
                    " restantes] Registro: ")
    consultas += 1
    clave = normalizar_entrada(entrada)
    registro = modbus_tuf.get(clave)   # sin KeyError

    if registro is None:
        print("\n[ERROR CONTROLADO] La direccion '" +
              entrada.strip() + "' no existe en")
        print("el mapa del TUF-2000M. Revise el")
        print("datasheet del fabricante.")
    else:
        mostrar_registro(clave, registro)
        exitosas += 1

print("\n" + "=" * 54)
print("Ciclo finalizado por control numerico (" +
      str(MAX_CONSULTAS) + " intentos).")
print("Consultas exitosas: " + str(exitosas) +
      " | Fallidas: " + str(consultas - exitosas))
print("=" * 54)
