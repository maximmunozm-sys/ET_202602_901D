albumes={
    'AL001': ['Tierra y Mar', 'Los Porteños', 'rock', 2018, 'SonidoSur', True],
    'AL002': ['Noche Eterna', 'Dark Room', 'metal',2020,'NightLabel', False],
    'AL003': ['Pop Hits 2022', 'Varios', 'pop', 2022, 'GlobalBeats', False],
    'AL004': ['Alma Latina', 'C. Reyes','salsa',2019,'RitmoVivo', True],
    'AL005': ['Jazz en Casa','The Blue Trio', 'jazz',2021,'BlueNote', False],
    'AL006': ['Electronica 5.0','Dj Phantom','electronica',2023,'WaveSound', False]
}

catalogo={
    'AL001': [9990, 8],
    'AL002': [11990, 0],
    'AL003': [7990, 15],
    'AL004': [9990, 4],
    'AL005': [13990, 2],
    'AL006': [8990, 7]
}


def leer_opcion():
    try:
        opcion=input("Elija la opcion que necesite: ")
        if opcion <= 1 or opcion <= 6:
            pass
    except ValueError:
        print("Ingrese un numero entero")

while True:
    try:
        print("========== MENU PRINCIPAL ==========")
        print("1. Copias por genero")
        print("2. Busqueda de albumes por rango de precio")
        print("3. Actualizar precio de album")
        print("4. Agregar album")
        print("5. Eliminar album")
        print("6. Salir")
    except ValueError:
        print("Ingrese un numero entero como es pedido.")
        