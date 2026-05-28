def dois_mais_proximos(vetor):
    if len(vetor) < 2:
        return None

    ordenados = sorted(vetor)

    melhor_par = ordenados[0], ordenados[1]
    menor_diferenca = abs(ordenados[1] - ordenados[0])

    for i in range(1, len(ordenados) - 1):
        diferenca = abs(ordenados[i + 1] - ordenados[i])

        if diferenca < menor_diferenca:
            menor_diferenca = diferenca
            melhor_par = ordenados[i], ordenados[i + 1]

    return melhor_par, menor_diferenca


print(dois_mais_proximos([9, 2, 7, 7, 2, 2, 1, 7, 7, 9]))