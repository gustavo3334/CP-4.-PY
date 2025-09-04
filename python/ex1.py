import random

matriz = []
soma_diagonal_principal = 0
soma_diagonal_secundaria = 0

m = int(input('digite as linhas: '))
n = int(input("digite as colunas: "))

for i in range(m):
    matriz.append([])
    for j in range(n):
        matriz[i].append(random.randint(1, 9))

for linha in matriz:
    print(linha)

for i in range(min(m, n)):
    soma_diagonal_principal += matriz[i][i]

print(f"Soma da diagonal principal: {soma_diagonal_principal}")

for i in range(min(m, n)):
    soma_diagonal_secundaria += matriz[i][n - 1 - i]

print(f'Soma da diagonal secundária: {soma_diagonal_secundaria}')


