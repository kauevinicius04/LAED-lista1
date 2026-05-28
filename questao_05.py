###Solucao letra A
def alguem_e_o_dobro_nao_ordenada(vetor):
    vistos = set()

    for valor in vetor:
        dobro = 2 * valor

        if dobro in vistos:
            return valor, dobro

        if valor % 2 == 0:
            metade = valor // 2

            if metade in vistos:
                return metade, valor

        vistos.add(valor)

    return None


print(alguem_e_o_dobro_nao_ordenada([9, 42, 21, 14, 25, 3, 19, 33, 45, 6]))

## Solucao Letra B
def busca_dobro_em_ordenada_positiva(vetor):
    i = 0
    j = 1

    while i < len(vetor) and j < len(vetor):
        if i == j:
            j += 1
            continue

        dobro = 2 * vetor[i]

        if vetor[j] == dobro:
            return vetor[i], vetor[j]

        if vetor[j] < dobro:
            j += 1
        else:
            i += 1

    return None


def alguem_e_o_dobro_ordenada(vetor):
    """ 
    usar esse sorted vai aumentar a complexidade, e o esperado era que a funcao ja recebesse o vetor ordenado,
    mas fiz isso para evitar erros por enquanto
    """
    negativos_abs = []
    positivos = []
    zeros = 0

    vetor = sorted(vetor) 

    for valor in vetor:
        if valor < 0:
            negativos_abs.append(-valor)
        elif valor == 0:
            zeros += 1
        else:
            positivos.append(valor)

    negativos_abs.reverse()

    if zeros >= 2:
        return 0, 0

    par = busca_dobro_em_ordenada_positiva(positivos)

    if par is not None:
        return par

    par = busca_dobro_em_ordenada_positiva(negativos_abs)

    if par is not None:
        valor, dobro = par
        return -valor, -dobro

    return None


print(alguem_e_o_dobro_ordenada([-45, -42, -33, -25, -21, -19, -14, -9, -6, -3]))