"""Busca sequencial e binária (item 3.3)."""


def busca_sequencial(lista, alvo, key=lambda x: x):
    """
    Percorre do início ao fim.
    Retorna o elemento ou None.
    Complexidade: O(n).
    """
    for item in lista:
        if key(item) == alvo:
            return item
    return None


def busca_binaria(lista_ordenada, alvo, key=lambda x: x):
    """
    Exige lista já ordenada pela mesma key.
    Retorna o elemento ou None.
    Complexidade: O(log n).
    """
    esq = 0
    dir_ = len(lista_ordenada) - 1
    while esq <= dir_:
        meio = (esq + dir_) // 2
        valor = key(lista_ordenada[meio])
        if valor == alvo:
            return lista_ordenada[meio]
        if valor < alvo:
            esq = meio + 1
        else:
            dir_ = meio - 1
    return None
