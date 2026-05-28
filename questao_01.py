def maior_impar(vetor):
    maior = None

    for valor in vetor:
        if valor % 2 != 0:
            if maior is None or valor > maior:
                maior = valor

    return maior


print(maior_impar([9, 42, 21, 14, 28, 3, 19, 32, 46, 6]))