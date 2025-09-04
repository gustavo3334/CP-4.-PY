import numpy as np


m = int(input("Digite um numero de linha: "))
n = int(input("Digite um numero par: "))


matriz = np.random.randint(-1, 100, size=(m, n))


pares = np.zeros_like(matriz)
impares = np.zeros_like(matriz)

for i in range(m):
    for j in range(n):
        if matriz[i, j] % 2 == 0:
            pares[i, j] = matriz[i, j]
        else:
            impares[i, j] = matriz[i, j]


print("\nMatriz original:")
print(matriz)
print("\nSubmatriz de números pares:")
print(pares)
print("\nSubmatriz de números ímpares:")
print(impares)
