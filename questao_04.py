def impar_com_frequencia_impar(vetor):
    """
    a funcao retorna apenas um número, mesmo que haja mais de um número ímpar com frequência ímpar. 
    Se houver mais de um, o resultado será o primeiro encontrado no dicionário de frequências, que não tem uma ordem garantida.
    Se não houver nenhum número ímpar com frequência ímpar, a função retorna None.
    """

    frequencias = {}

    for valor in vetor:
        if valor % 2 != 0:
            frequencias[valor] = frequencias.get(valor, 0) + 1

    for valor, quantidade in frequencias.items():
        if quantidade % 2 != 0:
            return valor

    return None

print(impar_com_frequencia_impar([9, 2, 7, 7, 2, 2, 1, 7, 7, 9]))