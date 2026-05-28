def contar_inversoes(vetor):
    def ordenar_e_contar(lista):
        if len(lista) <= 1:
            return lista, 0

        meio = len(lista) // 2

        esquerda, inv_esquerda = ordenar_e_contar(lista[:meio])
        direita, inv_direita = ordenar_e_contar(lista[meio:])

        ordenada, inv_meio = intercalar_e_contar(esquerda, direita)

        total = inv_esquerda + inv_direita + inv_meio

        return ordenada, total

    def intercalar_e_contar(esquerda, direita):
        resultado = []
        i = 0
        j = 0
        inversoes = 0

        while i < len(esquerda) and j < len(direita):
            if esquerda[i] <= direita[j]:
                resultado.append(esquerda[i])
                i += 1
            else:
                resultado.append(direita[j])
                inversoes += len(esquerda) - i
                j += 1

        resultado.extend(esquerda[i:])
        resultado.extend(direita[j:])

        return resultado, inversoes

    _, total = ordenar_e_contar(vetor)

    return total
## Na lista está incorreto sugerindo um valor de 22, mas o correto é 17
print(contar_inversoes([9, 2, 7, 7, 2, 2, 1, 7, 7, 9])) 