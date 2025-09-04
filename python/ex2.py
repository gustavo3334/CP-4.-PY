with open('resultado.txt', 'r')as f:
    matriz = [list(map(int, linha.split())) for linha in f]

soma_total = sum(sum(linha) for linha in matriz)

with open('resultado.txt', 'w') as f:
    f.write(f'A soma: {soma_total}')


