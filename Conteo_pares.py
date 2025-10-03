
pares = 0
impares = 0

for i in range(10):
    num = int(input(f"Ingrese el número {i+1}: "))
    if num % 2 == 0:
        pares += 1
    else:
        impares += 1

print("\nResultados finales:")
print(f"Cantidad de números pares: {pares}")
print(f"Cantidad de números impares: {impares}")