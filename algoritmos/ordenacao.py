"""
Cinco algoritmos de ordenação (item 3.1 e 3.2).
Ordenam listas de registros por chave extraída com key=...
Não usam sorted/list.sort da linguagem.
"""


def bubble_sort(lista, key=lambda x: x, reverso=False):
    dados = list(lista)
    n = len(dados)
    for i in range(n):
        trocou = False
        for j in range(0, n - 1 - i):
            a = key(dados[j])
            b = key(dados[j + 1])
            if (a > b and not reverso) or (a < b and reverso):
                dados[j], dados[j + 1] = dados[j + 1], dados[j]
                trocou = True
        if not trocou:
            break
    return dados


def selection_sort(lista, key=lambda x: x, reverso=False):
    dados = list(lista)
    n = len(dados)
    for i in range(n):
        idx = i
        for j in range(i + 1, n):
            a = key(dados[j])
            b = key(dados[idx])
            if (a < b and not reverso) or (a > b and reverso):
                idx = j
        if idx != i:
            dados[i], dados[idx] = dados[idx], dados[i]
    return dados


def insertion_sort(lista, key=lambda x: x, reverso=False):
    dados = list(lista)
    for i in range(1, len(dados)):
        atual = dados[i]
        k_atual = key(atual)
        j = i - 1
        while j >= 0:
            k_j = key(dados[j])
            if (k_j > k_atual and not reverso) or (k_j < k_atual and reverso):
                dados[j + 1] = dados[j]
                j -= 1
            else:
                break
        dados[j + 1] = atual
    return dados


def quick_sort(lista, key=lambda x: x, reverso=False):
    dados = list(lista)
    _quick(dados, 0, len(dados) - 1, key, reverso)
    return dados


def _quick(dados, inicio, fim, key, reverso):
    if inicio >= fim:
        return
    pivo = key(dados[(inicio + fim) // 2])
    i, j = inicio, fim
    while i <= j:
        if not reverso:
            while key(dados[i]) < pivo:
                i += 1
            while key(dados[j]) > pivo:
                j -= 1
        else:
            while key(dados[i]) > pivo:
                i += 1
            while key(dados[j]) < pivo:
                j -= 1
        if i <= j:
            dados[i], dados[j] = dados[j], dados[i]
            i += 1
            j -= 1
    _quick(dados, inicio, j, key, reverso)
    _quick(dados, i, fim, key, reverso)


def merge_sort(lista, key=lambda x: x, reverso=False):
    dados = list(lista)
    if len(dados) <= 1:
        return dados
    meio = len(dados) // 2
    esq = merge_sort(dados[:meio], key=key, reverso=reverso)
    dir_ = merge_sort(dados[meio:], key=key, reverso=reverso)
    return _merge(esq, dir_, key, reverso)


def _merge(esq, dir_, key, reverso):
    resultado = []
    i = j = 0
    while i < len(esq) and j < len(dir_):
        a = key(esq[i])
        b = key(dir_[j])
        if (a <= b and not reverso) or (a >= b and reverso):
            resultado.append(esq[i])
            i += 1
        else:
            resultado.append(dir_[j])
            j += 1
    while i < len(esq):
        resultado.append(esq[i])
        i += 1
    while j < len(dir_):
        resultado.append(dir_[j])
        j += 1
    return resultado
