matriz = [
    [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ],
    [
        [10, 11, 12],
        [13, 14, 15],
        [16, 17, 18]
    ],
    [
        [19, 20, 21],
        [22, 23, 24],
        [25, 26, 27]
    ]
]

valor = int(input("Ingrese el valor a buscar en la matriz: "))

encontrado = False

for nivel in range(3):
    for fila in range(3):
        for columna in range(3):
            if matriz[nivel][fila][columna] == valor:
                print(f"Valor {valor} encontrado en:")
                print(f" Nivel {nivel+1}, Fila {fila+1}, Columna {columna+1}")
                encontrado = True

if not encontrado:
    print(f"El valor {valor} no se encuentra en la matriz.")

