def busca_aproximada(vetor, k):
    if len(vetor) == 0:
        return False, None

    mais_proximo = vetor[0]

    for valor in vetor:
        if valor == k:
            return True, valor

        distancia_atual = abs(valor - k)
        melhor_distancia = abs(mais_proximo - k)

        if distancia_atual < melhor_distancia:
            mais_proximo = valor

    return False, mais_proximo

print(busca_aproximada([9, 42, 21, 14, 28, 3, 19, 32, 46, 6], 20))