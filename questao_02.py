def segundo_maior_impar(vetor):
    maior = None
    segundo = None

    for valor in vetor:
        if valor % 2 == 0:
            continue

        if maior is None or valor > maior:
            segundo = maior
            maior = valor

        elif valor != maior and (segundo is None or valor > segundo):
            segundo = valor

    return segundo


v = [9, 42, 21, 14, 28, 3, 19, 32, 46, 6]

print(segundo_maior_impar(v))