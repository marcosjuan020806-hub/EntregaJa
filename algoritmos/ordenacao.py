
"""
Cinco algoritmos de ordenação:
- Bubble Sort
- Selection Sort
- Insertion Sort
- Quick Sort
- Merge Sort

Os algoritmos recebem uma sequência de dados e retornam
uma nova lista ordenada.

Não utilizam sorted(), list.sort(), append(), pop() ou insert().
"""


def bubble_sort(lista, key=lambda x: x, reverso=False):
    dados = list(lista)
    n = len(dados)

    for i in range(n):
        trocou = False

        for j in range(n - 1 - i):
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
        indice_menor = i

        for j in range(i + 1, n):
            atual = key(dados[j])
            escolhido = key(dados[indice_menor])

            if (atual < escolhido and not reverso) or (
                atual > escolhido and reverso
            ):
                indice_menor = j

        if indice_menor != i:
            dados[i], dados[indice_menor] = (
                dados[indice_menor],
                dados[i],
            )

    return dados


def insertion_sort(lista, key=lambda x: x, reverso=False):
    dados = list(lista)

    for i in range(1, len(dados)):
        atual = dados[i]
        chave_atual = key(atual)
        j = i - 1

        while j >= 0:
            chave_anterior = key(dados[j])

            deve_mover = (
                chave_anterior > chave_atual
                and not reverso
            ) or (
                chave_anterior < chave_atual
                and reverso
            )

            if not deve_mover:
                break

            dados[j + 1] = dados[j]
            j -= 1

        dados[j + 1] = atual

    return dados


def quick_sort(lista, key=lambda x: x, reverso=False):
    dados = list(lista)

    _quick(dados, 0, len(dados) - 1, key, reverso)

    return dados


def _quick(dados, inicio, fim, key, reverso):
    if inicio >= fim:
        return

    meio = (inicio + fim) // 2
    pivo = key(dados[meio])

    i = inicio
    j = fim

    while i <= j:
        if not reverso:
            while i <= fim and key(dados[i]) < pivo:
                i += 1

            while j >= inicio and key(dados[j]) > pivo:
                j -= 1
        else:
            while i <= fim and key(dados[i]) > pivo:
                i += 1

            while j >= inicio and key(dados[j]) < pivo:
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

    esquerda = merge_sort(
        dados[:meio],
        key=key,
        reverso=reverso,
    )

    direita = merge_sort(
        dados[meio:],
        key=key,
        reverso=reverso,
    )

    return _merge(esquerda, direita, key, reverso)


def _merge(esquerda, direita, key, reverso):
    """
    Intercala duas sequências ordenadas.

    O vetor de resultado é criado com tamanho fixo.
    Cada posição é preenchida diretamente por índice.
    """

    tamanho = len(esquerda) + len(direita)
    resultado = [None] * tamanho

    i = 0
    j = 0
    k = 0

    while i < len(esquerda) and j < len(direita):
        chave_esquerda = key(esquerda[i])
        chave_direita = key(direita[j])

        deve_pegar_esquerda = (
            chave_esquerda <= chave_direita
            and not reverso
        ) or (
            chave_esquerda >= chave_direita
            and reverso
        )

        if deve_pegar_esquerda:
            resultado[k] = esquerda[i]
            i += 1
        else:
            resultado[k] = direita[j]
            j += 1

        k += 1

    while i < len(esquerda):
        resultado[k] = esquerda[i]
        i += 1
        k += 1

    while j < len(direita):
        resultado[k] = direita[j]
        j += 1
        k += 1

    return resultado
