
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
sumas_columnas = [0, 0, 0]

for fila in range(3):
    for col in range(3):
        sumas_columnas[col] += matriz[fila][col]

print("Matriz:")
for fila in matriz:
    print(fila)

print("\nSuma de cada columna:")
for i in range(3):
    print(f"Columna {i}: {sumas_columnas[i]}")
