def user(quanto):
    sequencia = [0, 1]
    while len(sequencia) < quanto:
        sequencia.append(sequencia[-1] + sequencia[-2])
    return sequencia[:quanto]
def monta_matriz(linha, coluna):
    numeros = user(linha * coluna)
    return [numeros[i*coluna:(i+1)*coluna] for i in range(linha)]
def imprime(imp):
    for linha in imp:
        print(' '.join(str(i) for i in linha))
def salva(imp, nome):
        with open(nome, 'w') as arquivo:
             for linha in imp:
                   arquivo.write(' '.join(str(i) for i in linha) + '\n')

linha = int(input("Linhas: "))
coluna = int(input("Colunas: "))
imp = monta_matriz(linha, coluna)
imprime(imp)
salva(imp, 'fibonacci_matriz.txt')