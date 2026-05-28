def elementos_em_comum(u, v):
    valores_de_v = set(v)
    ja_adicionados = set()
    comuns = []

    for valor in u:
        if valor in valores_de_v and valor not in ja_adicionados:
            comuns.append(valor)
            ja_adicionados.add(valor)

    return comuns

print(elementos_em_comum([9, 2, 7, 7, 2, 2, 1, 7, 7, 9], [2, 15, 19, 12, 33, 9, 17, 41, 54, 8]))