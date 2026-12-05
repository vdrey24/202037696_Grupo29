# Diccionario de registros del sensor MPU6050

registros = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": "0xFF",
        "sampling_rate": 1000
    },

    "0x3D": {
        "register_name": "ACCEL_YOUT_H",
        "bit_mask": "0xFF",
        "sampling_rate": 1000
    },

    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": "0x40",
        "sampling_rate": 100
    }
}

# Solicita al usuario una dirección hexadecimal
direccion = input("Ingrese una dirección hexadecimal (0x3B, 0x3D o 0x6B): ")

# Busca la dirección dentro del diccionario
if direccion in registros:
    print("\nInformación del registro:")
    
    for clave, valor in registros[direccion].items():
        print(f"{clave}: {valor}")
else:
    print("\nError: la dirección ingresada no existe.")