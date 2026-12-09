"""Estatísticas simples sobre tempos de espera (mediana e percentis)."""

from algoritmos.ordenacao import merge_sort


def mediana(valores):
    """
    Retorna a mediana dos valores.

    Pré-condição:
        valores é uma sequência de números (pode ser vazia).
    Pós-condição:
        - sequência vazia: retorna 0.0
        - quantidade ímpar: retorna o elemento central
        - quantidade par: retorna a média dos dois elementos centrais
    """
    dados = merge_sort(valores)
    n = len(dados)
    if n == 0:
        return 0.0
    meio = n // 2
    if n % 2 == 1:
        return float(dados[meio])
    return (dados[meio - 1] + dados[meio]) / 2


def percentil(valores, p):
    """
    Retorna o percentil p (0 a 100) por interpolação linear
    (mesmo método padrão do NumPy).

    Pré-condição:
        0 <= p <= 100 e valores é uma sequência de números.
    Pós-condição:
        - sequência vazia: retorna 0.0
        - p = 0 retorna o menor valor; p = 100 retorna o maior;
          p = 50 coincide com a mediana.
    """
    if p < 0 or p > 100:
        raise ValueError("O percentil deve estar entre 0 e 100.")
    dados = merge_sort(valores)
    n = len(dados)
    if n == 0:
        return 0.0
    posicao = (p / 100) * (n - 1)
    baixo = int(posicao)
    fracao = posicao - baixo
    if baixo + 1 >= n:
        return float(dados[baixo])
    return dados[baixo] + (dados[baixo + 1] - dados[baixo]) * fracao
